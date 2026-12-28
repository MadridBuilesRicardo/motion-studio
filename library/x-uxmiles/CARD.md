# Ficha · x-uxmiles

- **Fuente:** https://x.com/uxmiles/status/2104962333936353601
- **Duración / formato:** 10.0 s · 1920x1080 @ 60.0fps
- **Cortes detectados:** 0 (plano medio 10.05 s)
- **Ingerido:** carpeta con frames/, cuts/, strips/ (densos, 12 fps × 1 s, hechos a mano), contact.jpg, beats.json

## En una línea
Una sola toma de 10 s en la que el knob blanco de un toggle se desprende, se vuelve una pelota con física y va "operando" la interfaz (slider, notificaciones, teclado) rebotando sobre el beat de 120 BPM, hasta que escribe "retry", pulsa return y todo se rebobina con un zoom-out para cerrar en loop perfecto. Se ve de alto nivel porque hay **un solo protagonista físico** que conecta todos los estados: nunca hace falta un corte ni una transición decorativa.

## Gramática (lo que copiamos; nunca el contenido, logos ni personajes)
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | 0 cortes. 119.8 BPM (periodo 0.501 s). La pelota toca una superficie en casi cada beat: notificaciones en 2.47 / 2.97 / 3.47, teclas r-e-t-r-y en 3.97 / 4.47 / 4.97 / 5.47 / 5.97, return en 6.98 (todos coinciden con `hits`). El slider (0.4–2.1 s) es la única fase "continua", sin impactos: es la intro antes del groove. Respira al final: 8.3–10.0 s casi quieto (toggle apagado + cursor), que es la cola del loop. |
| Transiciones | Ninguna transición de edición. Los relevos son **físicos**: (1) 0.2 s el knob del toggle salta y el pill azul se estira hasta convertirse en la pista del slider; (2) ~0.35 s la pelota aterriza en el extremo izquierdo del slider y *es* el thumb; (3) 2.1 s al llegar a 100 el thumb vuelve a saltar como pelota; (4) cada notificación que la pelota golpea se desenfoca/desvanece y la siguiente sube; (5) 6.0 s paneo rápido con motion blur hacia la tecla return; (6) 7.0–8.3 s zoom-out + rebobinado de toda la línea de tiempo en reversa hasta el estado inicial. |
| Cámara | Cámara virtual siempre en movimiento, tipo follow-cam con retraso: sigue a la pelota manteniéndola en el tercio superior-central. Deriva lenta a la derecha durante el slider (acompaña al thumb), sube/baja con las notificaciones, whip-pan lateral con blur en 6.0 s, **zoom-out a ~35 %** en 7.3–7.8 s que revela el "mapa" completo (toggle, slider, stack, teclado en miniatura) y push-in de vuelta al toggle en 8.0–8.3 s. La retícula de puntos del fondo es la que delata el movimiento de cámara (parallax 1:1). |
| Easing / física | Pelota con gravedad real: arco parabólico, ápice a mitad de beat, **squash** en el impacto (elipse ~1.7 : 0.6, dura 1 frame a 12 fps ≈ 3–4 frames a 60) y recuperación inmediata a círculo con leve stretch vertical al despegar. El thumb del slider avanza con ease-out largo: incrementos por 1/12 s de 9, 9, 8, 8, 7, 6, 6, 6, 5, 4, 3, 2, 1… (≈ `power3.out` en 1.6 s). El valor del tooltip hace roll de dígitos (se ve "9₈", "8₈" en transición vertical). Toggle: knob se desliza ~0.15 s con leve estiramiento horizontal. Las notificaciones entran con spring suave, sin overshoot visible. |
| Tipografía | Sans de sistema tipo SF Pro / Inter: título semibold blanco ("Slider", "Gravity", "Messages") + subtítulo regular gris claro ("Reached 100", "Something is falling", "What now?") + "now" gris a la derecha. Teclas con letras medium blancas. Tooltip del slider en bold dentro de una cápsula gris. Microcopy con humor que narra la física ("Something is falling", "What now?", "retry"). |
| Composición | Fondo casi negro con retícula de puntos. Elementos iOS-like a escala real de UI, pero la cámara los encuadra grandes (1080p, UI ocupa ~40 % del ancho). La pelota blanca es el punto de mayor contraste siempre; todo lo demás es gris oscuro con un único acento azul. Composición diagonal descendente: toggle arriba-izq → slider → stack → teclado abajo-der, que el zoom-out final revela como un "tablero". |
| Color / textura | Paleta mínima: fondo ~#0B0B0D, superficies #1C1C1E–#2C2C2E, acento azul iOS ~#0A84FF (toggle on, fill del slider, iconos, burbuja "retry"), blanco puro para la pelota/knob. Motion blur real en paneos y en el zoom-out (subframes). Sin grano, sin glow. Sombras casi nulas: la profundidad sale de escala y blur. |
| Sonido | Pista a ~120 BPM con percusión marcada; cada impacto de la pelota cae en un beat (las teclas son literalmente la percusión). Los `hits` más densos de 0.87–1.67 s coinciden con el tramo del slider/tick marks. |

## Planos (lista)
Una sola toma; se listan **estados** dentro del plano continuo.
| # | t | Qué se ve | Técnica | Transición de salida |
|---|---|---|---|---|
| 1 | 0.00–0.25 | Cursor hace clic en toggle apagado; se enciende en azul | Toggle con knob que se desliza | El knob sale disparado hacia arriba como pelota; el pill azul se estira a la derecha y se convierte en pista |
| 2 | 0.25–2.10 | Slider 0→100 con tooltip contador y ticks que se iluminan en azul | Thumb = pelota; ease-out largo; roll de dígitos; cámara deriva a la derecha | Al llegar a 100 el thumb salta (pelota) |
| 3 | 1.70–3.90 | Stack de notificaciones: "Slider · Reached 100", "Gravity · Something is falling", "Messages · What now?" + campo "Reply" | La pelota rebota sobre cada tarjeta en el beat; la golpeada se desenfoca y sale; la siguiente sube | La pelota cae hacia el teclado que asoma abajo |
| 4 | 3.90–6.00 | Teclado QWERTY; la pelota rebota sobre R, E, T, R, Y y el campo muestra "r", "re", "ret", "retr", "retry" | Rebote on-beat = tecla pulsada; squash en cada impacto | Paneo rápido a la derecha con motion blur |
| 5 | 6.00–7.00 | Tecla return grande; la pelota sube y cae sobre ella | Anticipación: un rebote más alto (1 s en vez de 0.5 s) antes del golpe final | Aparece burbuja azul "retry" |
| 6 | 7.00–8.30 | Zoom-out: todo el tablero en miniatura; slider baja 45→23→9→0, notificaciones reaparecen, pelota vuelve hacia arriba | Rebobinado (timeline en reversa) + zoom-out/push-in | Push-in al toggle, que se apaga |
| 7 | 8.30–10.05 | Toggle apagado, cursor entra y se posa sobre el knob | Hold / cola del loop | Loop al frame 0 (SSIM primero-último = 0.958; solo difiere ~2 % de escala) |

## Cómo se logra la continuidad sin cortes
1. **Un objeto relevo (baton).** La pelota blanca es el mismo elemento de principio a fin: knob del toggle → thumb del slider → proyectil que golpea notificaciones → "dedo" que pulsa teclas → vuelve a ser knob. Cada componente se construye *alrededor* de la pelota en el momento en que la pelota llega, así que el ojo nunca pierde el hilo.
2. **Morph de contenedor en el relevo.** El pill azul del toggle se estira horizontalmente y se convierte en la pista del slider (0.2–0.35 s): mismo color, misma altura, cambia ancho y radio. Es un morph de forma, no un crossfade.
3. **Cámara virtual que sigue al protagonista.** Todo vive en un lienzo grande y la cámara (un `translate` + `scale` del mundo) persigue a la pelota con retraso. Como los componentes están dispuestos espacialmente (diagonal descendente), "pasar al siguiente estado" es simplemente desplazar la cámara. La retícula de puntos confirma que es un movimiento de cámara y no un cambio de escena.
4. **Causalidad narrativa.** Cada estado es consecuencia del anterior: el slider llega a 100 → llega la notificación "Slider Reached 100"; algo cae → "Gravity: Something is falling"; ¿y ahora? → teclado; escribir "retry" + return → rebobinado. La lógica causal sustituye al corte.
5. **Paneo con motion blur donde la distancia es grande** (6.0 s): el whip oculta el trayecto sin romper la toma.
6. **Cierre por rebobinado con zoom-out.** En lugar de cortar al inicio, la cámara se aleja, muestra todo el recorrido y reproduce la línea de tiempo en reversa hasta el estado 0, que se sostiene 1.7 s. Resultado: loop perfecto y un "reveal" de la arquitectura completa como clímax.

## Técnicas reutilizables → TECHNIQUES.md
- **Objeto relevo (baton físico)** — un único elemento con física recorre todos los componentes; cada componente "nace" donde aterriza. GSAP: timeline maestra con el objeto como tween continuo (x/y en arcos, `power2.out` subida / `power2.in` caída) y los componentes con `.from()` sincronizados al impacto.
- **Rebote en el beat con squash & stretch** — ápice a mitad de beat, impacto exacto en el beat, `scaleX 1.6 / scaleY 0.6` durante 3 frames con `transformOrigin: "50% 100%"`.
- **Follow-cam con retraso sobre retícula** — el mundo se mueve con `gsap.quickTo` o lerp 0.12 por frame hacia la posición del protagonista; la retícula de puntos da la lectura de cámara.
- **Rebobinado con zoom-out para loop** — `tl.reverse()` de la timeline de estados (o `tl.tweenTo(0)` acelerado ×3–4) mientras la cámara hace `scale 1→0.35→1` con `power3.inOut`.
- Reusa del catálogo: **Paneo rápido con desenfoque de movimiento**, **Desenfoque de movimiento por subframes**, **Una forma que nunca corta (UI morph)**.

## Lo que la hace de alto nivel (y cómo lo mediríamos)
- **Cero cortes, cero transiciones decorativas**: medible con `cuts.json` = 0 y verificando que cada cambio de estado tenga una causa física visible (checklist por estado: ¿qué objeto conecta A con B?).
- **Sincronía impacto–beat**: ≥ 8 impactos que caen a < 1 frame (16 ms a 60 fps) de un beat de `beats.json`. Aquí: 9 de 9 en el tramo 2.47–6.98 s.
- **Un solo protagonista de máximo contraste**: la pelota blanca es el píxel más brillante en el 100 % de los frames; medible con un luma-max tracking.
- **Física creíble**: squash visible en cada impacto, arcos parabólicos (no lineales), ease-out del slider con desaceleración monotónica.
- **Loop perfecto**: SSIM primer/último frame ≥ 0.95 (aquí 0.958).
- **Narrativa en microcopy**: los textos de UI narran lo que pasa ("Something is falling", "What now?", "retry"), convirtiendo una demo de componentes en una historia de 10 s.
