# Ficha · x-hyperframes-hypereffects

- **Fuente:** https://x.com/HyperFrames_/status/2128183062358028359 (HeyGen, lanzamiento de Hyper Effects, 2-dic-2026, 477 k vistas)
- **Duración / formato:** 51.3 s · 1920x1080 @ 30 fps · música ~133 BPM, sin voz (whisper solo saca "People" con certeza 0,33)
- **Cortes detectados:** 4 por el script (13.4, 30.4, 40.4, 48.2). Mirando tiras a 8 fps hay ~14 cambios de escena: casi todos son transiciones continuas que scdet no ve.
- **Ingerido:** frames/, cuts/, strips/ (más `my_a…my_d.jpg`: tiras propias de 1 s alrededor de cada cambio), contact.jpg, beats.json, curve-phone-rise.json

## En una línea
Lanzamiento de producto sin voz donde **cada escena nace de un objeto de la anterior**: el título 3D de globos deja pasar un celular, el celular se voltea y cae en un escritorio cenital, sus notificaciones salen en abanico, los comentarios llevan a la app, la app a una rueda de 100 tarjetas, una tarjeta al editor… Un solo verde de marca une metraje, 3D y UI.

## Gramática
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | Escenas de 1,5–4 s; ningún plano quieto más de ~1,5 s. Respira solo en el cierre (48–51 s, título quieto con pulso de blur). |
| Transiciones | 0–3 s celular sube por DETRÁS de las letras-globo (capa entre letras); 4–5 s el celular gira y muestra la espalda → match a la espalda del celular cenital en un escritorio verde (5.2 s); 8.5 s notificaciones que salen del celular y se abren en abanico; 13.4 s fundido de la lista de comentarios a la UI oscura; 15.5–17.5 s carrusel horizontal que acelera con blur de movimiento; 19.6–21.5 s fondo de puntos verdes (halftone) que se disuelve en la UI; 25–27 s círculos con degradé que rotan y se abren como iris para dejar ver el video; 30.4–31.6 s zoom-out por marcos anidados hasta un punto; 31.6 s el punto se vuelve la palabra "videos"; 37–38 s el ícono de YouTube se vuelve un globo terráqueo; 40.4–41.5 s la ventana del navegador se cierra y la cámara se aleja a la Tierra (blur de movimiento fuerte) y aparece el dock; 46.4 s la ventana de la app se encoge y una foto crece desde su centro. |
| Cámara | Push-ins y alejamientos continuos; la "cámara" vuela en 3D en la escena del escritorio (5–9 s) y en el alejamiento a la Tierra (40.5–41.3 s). |
| Easing / física | Entradas rápidas que frenan fuerte (expo/back.out). Medido: la subida del celular (1.6–2.6 s) da `back.out(3.0)` en 0,97 s, pero la medida fue de "ink" (cobertura de la ROI), contaminada por los globos que también se mueven: tómala como pista. Letras de "went viral" y "around the" caen una a una por una curva con gravedad (35.5–37.8 s), stagger ~0,05 s. |
| Tipografía | Grotesca redondeada blanca, peso medio, frases cortas centradas ("Built from videos that went viral", "around the", "and in the desktop app"); título 3D inflado (globo verde cromado) al inicio y título plano blanco con sombra al cierre. |
| Composición | Centrado casi siempre; fondo oscuro #1f1e1c en UI y titulares; dos escenas a sangre de color (verde menta del escritorio, degradé violeta→verde de los círculos). |
| Color / textura | Un verde de marca (#2fd78a aprox.) en globos, puntos, bordes, cursor y logo. Halftone de puntos como textura de transición. |
| Sonido | Música electrónica ~133 BPM sin voz; no se midió sincronía de cortes. |

## Planos
| # | t (s) | Qué se ve | Técnica | Salida |
|---|---|---|---|---|
| 1 | 0–4.0 | Título "Hyper Effects" de globos verdes 3D; un celular sube por detrás de las letras y muestra Instagram y luego un video con contorno neón | Objeto que atraviesa el titular (capa entre letras) | el celular gira a su espalda |
| 2 | 4.0–8.4 | Espalda del celular → escritorio cenital menta (audífonos, papel "How to write better hooks"), el celular se enciende 9:41 | Match por la espalda del celular | notificaciones |
| 3 | 8.4–13.4 | Notificaciones de comentarios salen del celular en abanico → lista de comentarios; se teclea "Oh, I just used HyperFrames Studio" y vuela una mascota 3D verde | Notificaciones que salen del objeto | fundido |
| 4 | 13.4–17.5 | UI oscura de la app → carrusel de efectos que acelera a la izquierda con blur | Carrusel con énfasis | blur de velocidad |
| 5 | 17.5–21.5 | "100+ effects" sobre rueda de tarjetas en arco que gira; fondo de puntos verdes; el cursor elige "viral" | Anillo de artefactos | puntos que se disuelven |
| 6 | 21.5–24.5 | Editor "Apply edits": se suelta un clip y sale editado ("easier", "think") | Pedido → resultado | círculos |
| 7 | 24.5–30.4 | Círculos con degradé que rotan; se abre el video con texto "okay"; tres videos editados lado a lado | Iris de círculos | zoom-out anidado |
| 8 | 30.4–31.6 | Marcos dentro de marcos que se encogen a un punto | Zoom-out anidado (Droste) | el punto es la palabra |
| 9 | 31.6–38.5 | "videos" → "Built from videos that went viral" con íconos de redes que orbitan → tarjetas debajo → las letras caen → "around the" → ícono de YouTube se vuelve globo | Letras con gravedad · ícono que se vuelve objeto | globo → app sobre la Tierra |
| 10 | 38.5–46.4 | App sobre la Tierra; cerrar ventana → alejamiento orbital → dock → clic en el ícono → "and in the desktop app" | Zoom-out a la Tierra | ventana que se vuelve foto |
| 11 | 46.4–51.3 | Foto con borde verde + "Hyper Effects" que sube por máscara; pulso de blur y fundido | Título por máscara | fin |

## Técnicas reutilizables → TECHNIQUES.md
1. Objeto que atraviesa el titular (capa entre letras).
2. Zoom-out por marcos anidados hasta un punto que se vuelve palabra.
3. Letras que caen con gravedad (salida de frase).
4. Ícono que se vuelve el objeto de la escena siguiente (afina "Relevo de objeto").
5. Refuerza: Anillo de artefactos, Carrusel con énfasis, Zoom-through.

## Lo que la hace de alto nivel
- Continuidad de objeto en ~12 de 14 cambios: se cuenta mirando las tiras (`my_a…my_d`).
- Un solo verde y un solo fondo oscuro unen metraje real, 3D y UI.
- Débil para hackü: muchos estilos visuales seguidos (globos 3D, cenital, halftone, círculos) y 51 s sin voz ni titular de beneficio claro hasta el 33 s.
