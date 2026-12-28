# Ficha · gh-vibha-claude-video-effects (solo ideas)

- **Fuente:** https://github.com/Vibha-Ramprakash/claude-video-effects (56 efectos para talking heads, skill `/effects` de Claude Code, @vibha.in.progress). Clon temporal fuera de la biblioteca, solo para leer README y SKILL.md.
- **Licencia — leer antes de usar:** el README dice PolyForm **Shield** 1.0.0, pero el archivo `LICENSE` dice PolyForm **Noncommercial** 1.0.0 ("Strictly non-commercial… no puede ir dentro de un producto, curso, plantilla, plugin o app"). Tomamos la más estricta. hackü es comercial: **no copiamos código, prompts, fuentes ni modelos de este repo**; aquí solo se catalogan las ideas, con recetas escritas por nosotros. No leí `scripts/fx.py`.
- **Video:** el repo no trae videos de muestra (solo `assets/preview.jpg`, que no abrí). No vi ningún efecto en movimiento.

## En una línea
Un catálogo de 56 efectos de reel sobre una persona que habla a cámara, todos con la misma regla: seguir la cara y nunca taparla (lo que taparía la cara va detrás de la cabeza, usando recorte de persona). Más útil como lista de ideas que como estilo: muchos son clichés de reel o chocan con hackü.

## Método de la skill (cómo trabaja, en palabras nuestras)
1. Tiempos por palabra: transcribe con tiempos y ubica "cuando digo X".
2. Plan en JSON junto al video: lista de `{efecto, inicio, fin, texto}`; ventanas cortas de 1,5–4 s por efecto.
3. **Stills de chequeo antes del render**: renderiza 1 frame en la mitad de cada efecto y los mira (¿tapa la cara?, ¿se corta en el borde?, ¿se lee?); corrige y recién ahí renderiza.
4. Zoom nunca más de 2× (para no perder nitidez). Efectos de cámara primero cuando se superponen.
5. Honestidad: "es un borrador, la persona aprueba antes de publicar".

## Inventario de ideas (agrupado) y qué tenemos ya
| Grupo | Efectos (nombre del repo) | En nuestro catálogo | Para hackü |
|---|---|---|---|
| Texto detrás de la persona | backdrop-word, pastel-word, red-collage, huge-strike, crayon-write, fire-word, led-sign, cover-star | "Texto gigante detrás del sujeto recortado", "La palabra del dolor se tacha" | sí (sin fuego ni LED) |
| Cosas que orbitan la cabeza | orbit, logo-pop, carousel-spin, lineup, glass-widgets | "Persona recortada con UI orbitando", "Anillo de artefactos" | sí; glass-widgets 🚫 (liquid glass) |
| Pilas y muros detrás | noise, profile-wall, headline-wall, fan-build, phone-fan, place-in-grid, check-pills | "Pila / abanico de tarjetas", "Muro → un actor" | sí; contador que sube 🚫 |
| UI que confirma lo que se dice | todo, checklist, apple-toggles, messages, comment-box, tap, tier-list | "Checklist persistente por plano", "Pedido → selector → confirmación", "Aprobar en primer plano" | sí ⭐ |
| Cámara | locked-on (corchetes que siguen la cara), lean-in (punch-in en una palabra), slow-push, over-the-shoulder-zoom, speed-ramp | "Chip anclado al gesto"; locked-on = HUD 🚫 | lean-in y slow-push sí |
| Marco / formato | reel-frame (el video se encoge a tarjeta de reel), split-headline, headline-box, broll-split, swipe (antes/después) | "El metraje se vuelve el archivo que se sube" | sí |
| Gestos de edición | wave-trim (los silencios colapsan en la onda), select-resize (caja de selección agarra una cifra y la agranda), pause-point (congelar + flecha a mano), the-bill (instrucciones impresas como recibo), timeline, knockout-text, dot-reveal | parcial: "Anotaciones manuscritas", "Carga en dither" | wave-trim, the-bill, select-resize sí |
| Ruido / glitch | uninstall, rabbit-hole, reject-stamp, shortcut-rain, confetti-slam, countdown-flip, moody, speed-ramp | "Glitch RGB por rebanadas" | casi todo cliché; 🚫 |

## Técnicas reutilizables → TECHNIQUES.md (recetas propias)
1. Zona prohibida de la cara (nueva).
2. Los silencios colapsan en la onda (nueva).
3. Instrucciones que salen impresas como recibo (nueva).

## Lo que vale de este repo
- La regla "nada tapa la cara" como chequeo automático, y los stills de chequeo antes del render (barato y evita re-renders).
- No vale: estilo propio; son efectos sueltos de reel sin historia.
