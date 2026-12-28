# Ficha · x-poke-campaign

- **Fuente:** https://x.com/interaction/status/2062575428213285352 (Poke, "Say hi to the new Poke! 🌴 Now officially approved by Apple to text on Apple Messages", 2026-06-04, 5,0 M vistas, 5,5 k likes)
- **Duración / formato:** 42.9 s · 1440x1080 (4:3) @ 29.97 fps, con música
- **Cortes detectados:** 7 (plano medio 5.36 s) → casi todo es UNA toma continua de UI; scdet solo ve los saltos de escala/reencuadre
- **Ingerido:** carpeta con frames/, cuts/, strips/ (+ `strips/extra/` a 5 y 10 fps del tramo continuo), contact.jpg, beats.json
- **Nota:** la cola dice "campaña de 7 videos", pero el post trae **un solo video** (yt-dlp sin cookies, playlist de 1 entrada). Es la pieza de lanzamiento de la campaña; los otros 6 serían posts aparte.

## En una línea
Demo de producto sin VO ni titulares: la conversación real en iMessage ES el guion. Cada mensaje del usuario provoca una UI nativa (selector de horas, lista de opciones, mapa, lista de restaurantes con radio), se elige una cosa, la UI colapsa en una burbuja de "Selected option" y la charla sigue. Fondo blanco infinito, cámara que acerca la burbuja hasta llenar el cuadro, cambios de estado en los downbeats de 122 BPM.

## Gramática (lo que copiamos; nunca el contenido, logos ni personajes)
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | 122 BPM (período 0,49 s, compás 1,97 s). Un "turno" de conversación por compás o dos: hoja de hora llega en el downbeat 6,12 s; "Indian · Selected option" aparece en el downbeat 12,02 s. Entre turnos la UI nunca está quieta (scroll lento, burbujas que entran). Respira solo al final (Poke.com sobre blanco, 40,5–42,9 s). |
| Transiciones | Casi sin cortes: (1) 0,1–3,6 s el ícono de Poke a pantalla completa se aleja y se vuelve el avatar fijado en Mensajes (escala continua); (2) 3,6–4,7 s zoom-through a la burbuja-pista sobre el avatar ("sarah wants to grab dinner tmrw"): el teléfono desaparece y la burbuja queda sola, desenfocada → nítida en ~0,4 s; (3) 22,2 s pull-back al teléfono entero y luego push-in de nuevo (≈26 s); (4) 26,7 s fundido a blanco → lista de capacidades como burbujas; (5) muro de íconos → Poke.com. |
| Cámara | Push-in a la burbuja (macro tipográfico) y luego la cámara se queda a escala de UI 1:1 grande, haciendo scroll vertical lento con el contenido. Un solo pull-back (22–24 s) para recordar "esto pasa en tu iPhone". |
| Easing / física | Hojas que suben con resorte suave sin overshoot visible (~0,35 s de abajo a su sitio, 5,8→6,15 s) mientras el fondo pasa de blanco a gris 70 % en ~0,25 s. Toque = el ítem baja su opacidad a ~40 % durante 0,3–0,4 s (11,5–11,8 s) y LUEGO la lista entera se reemplaza por la burbuja resultado (corte de estado en 1 frame, 12,0 s). Tapback (👍 azul) pop con overshoot en ~0,2 s (13,0 s). |
| Tipografía | Solo SF Pro del sistema, tamaño de UI. Cero titulares superpuestos: el copy es el texto de las burbujas ("locked friday", "what r u in the mood for?", "found a few solid spots near you"). Minúsculas, voz de chat. |
| Composición | La burbuja ancla ocupa el tercio superior; la hoja sube desde abajo y tapa el resto. El teléfono solo se ve 3 veces; casi todo es UI sin marco, recortada, enorme para leer en celular. Fondos blancos sin textura; sombras muy suaves. |
| Color / textura | Blanco + grises iOS + azul del sistema para lo seleccionable/seleccionado; el azul de Poke solo en el ícono. Fotos de comida como único color cálido. Atenuación gris (no negra) del fondo bajo las hojas. |
| Sonido | Pista electrónica limpia a 122 BPM; los cambios de estado caen en downbeats (6,12 / 12,02 s) y sobre hits medidos (7,59 selección 7:30 PM ≈ beat 7,595). |

## Planos (lista)
| # | t | Qué se ve | Técnica | Transición de salida |
|---|---|---|---|---|
| 1 | 0,0–1,3 | Ícono Poke enorme ↔ fila de avatares fijados (Braden · Poke · Sydney) | El ícono se vuelve avatar (escala) | Zoom-out continuo |
| 2 | 1,3–3,6 | Avatares + "Nikki Freeman" → iPhone con la lista de Mensajes; aparece burbuja-pista sobre Poke | Pull-back revela el dispositivo | Push-in a la burbuja |
| 3 | 3,6–5,8 | "sarah wants to grab dinner tmrw" sola en blanco, de blur a nítida | Zoom-through a la burbuja | Hoja sube debajo |
| 4 | 5,8–8,6 | Hoja "Dinner with Sarah · Pick a Time" (jue/vie/sáb, chips de hora); fondo gris; scroll; 7:30 PM se pone azul (~7,6 s) | **Pedido → selector → confirmación** | La hoja sale, queda el chat |
| 5 | 8,6–11,9 | "locked friday" / "what r u in the mood for?" + lista de cocinas; toque en Indian | Ancla + lista con toque | Lista colapsa en burbuja |
| 6 | 12,0–14,6 | "Dinner Choice ✓ · Indian Selected option" → "want me to find a spot?" + 👍 → "where are you rn?" | Selección que colapsa en burbuja | Sube teclado |
| 7 | 14,6–17,8 | Teclado con "Current Location" → mapa compartido | Botón contextual → resultado (mapa) | Hoja de restaurantes |
| 8 | 17,8–21,6 | "Anything catching your eye?" lista con fotos; radio en Zareen's (~20,4 s) | Selector de lista + radio | Colapsa en tarjeta "Zareen's" |
| 9 | 21,6–26,6 | Pull-back al iPhone: link de Maps "only 0.16 mi away" → nota de voz → "sure, I'll remind you on time" | Pull-back de contexto + push-in | Fundido a blanco |
| 10 | 26,7–35,5 | Lista de capacidades como burbujas (Email, Calendar, Reminders, Automations, Image Search, Web Search) con scroll; "Connect Gmail/Notion/Todoist" → "connect all your favorite tools" | Lista que hace scroll infinito | Muro de íconos |
| 11 | 35,5–40,5 | Muro de íconos de apps que desliza horizontal en filas alternas | Muro de integraciones | Fundido a blanco |
| 12 | 40,5–42,9 | "Poke.com" serif negro sobre blanco | End card mínima | — |

## Técnicas reutilizables → TECHNIQUES.md
- **Pedido → selector → confirmación** (§I, ahora visto; receta afinada con tiempos reales).
- **La UI elegida colapsa en burbuja-recibo** (nueva).
- **Guion = conversación, sin titulares** (nueva).
- **Zoom-through a la burbuja-pista** (sumado como variante a "Zoom-through a un elemento").

## Lo que la hace de alto nivel (y cómo lo mediríamos)
- **Cero texto ajeno a la UI:** todo lo que se lee es producto real. Medida: 0 titulares superpuestos en 40 s.
- **Causa → efecto en cada compás:** cada mensaje produce una UI, cada toque produce un recibo. Medida: ningún tramo > 2 s sin cambio de estado (salvo end card).
- **Estados en el downbeat:** hoja (6,12 s) y recibo (12,02 s) a < 1 frame del downbeat medido.
- **Legibilidad móvil:** la UI se muestra recortada a 2–3× su tamaño en iPhone; el texto de las burbujas mide ~3 % de la altura del cuadro.
- **Una sola paleta (blanco/gris/azul sistema):** el único color cálido son las fotos de comida → el ojo va a la elección.
