# Ficha · x-emberxbt-blender-course

- **Fuente:** https://x.com/Emberxbt/status/2135430106822717726 → artículo de X "Claude Opus 5.6 + Blender: The Full Course (8 Builds, Every Prompt)" (22-dic-2026). yt-dlp no baja artículos; el texto completo y los prompts se bajaron con `api.fxtwitter.com` y quedan en `article.md` (copia local de referencia).
- **Video:** no tiene video propio; cita posts de otros (incluido `x-rezait-blender-pov`, que sí ingerimos). Los otros videos citados no los vi.
- **Ojo:** las cifras de tiempo y tokens son las que dicen los autores de cada post; el propio artículo avisa que no las verificó y que 2 de los casos son promoción de Higgsfield.

## En una línea
Un método corto para trabajar con Claude en Blender: conectar una vez, llenar una tarjeta de 6 líneas antes de cada pedido, decidir quién revisa cada cosa (script, render o persona) y 8 recetas de "Build" + "Push" con los corchetes para cambiar.

## Método que enseña
| Pieza | Qué dice |
|---|---|
| Dos modos | En vivo (Claude ⇄ ventana de Blender, conector oficial de Blender Lab, Blender ≥ 5.1) para aprender y arreglos chicos; en segundo plano (Claude Code escribe un script y corre `blender -b --factory-startup -P build.py`) para películas y renders largos. El conector ejecuta código sin protección: usar una copia o una máquina sin datos sensibles. |
| Reglas de la casa (CLAUDE.md) | 1 unidad = 1 metro, Z arriba; nombrar cada objeto; cambiar solo lo pedido; guardar versión antes de cada paso grande; render chico después de cada paso y decir qué se ve mal; 2 rondas de arreglo y parar; si falla una llamada de Python, buscar en la doc de Blender 5. |
| **Quién lo revisa** | ¿Se puede contar o medir? → script (tamaños, huecos, nombres, frames). ¿Se ve en una imagen? → render (luz, color, encuadre). ¿Hay que sentirlo? → persona (ritmo, ánimo). `check.py` después de cada build: hueco entre cada objeto y su apoyo, objetos que se cruzan, tamaño real vs. pedido, todo lo importante dentro de cámara, mallas sin material, nombres por defecto; PASS/FAIL con el número real y no arreglar nada hasta que la persona vea la lista. El movimiento lo revisa una persona. |
| **Tarjeta de 6 líneas** | QUÉ · TAMAÑO · ASPECTO (foto adjunta: "copia la luz, no la forma") · CÁMARA (lente, altura) · CHEQUEOS · PARAR (una imagen, dos rondas, luego preguntar) + "antes de construir dime qué falta o qué no está claro en esta tarjeta, y espera". |
| Build + Push | Cada receta tiene un prompt para la primera versión y otro para "que se vea caro". Ej. comercial de postre: una luz grande suave detrás + cartón blanco de relleno + 90 mm bajo + push-in lento; primero el chorro con geometría animada, fluido solo si se ve mal; 4 stills antes de renderizar. Push: "compara con una foto real de comida y agrega lo que capturaría una cámara: migas, bordes irregulares, brillo húmedo, huellas en el acero, foco corto; antes y después lado a lado". |
| Otras recetas | Casa desde un plano (tabla de medidas que la persona corrige antes de levantar muros; sol por fecha y hora); cuarto que parece filmado (desorden + cámara en mano); oscuridad con una sola linterna y niebla a 8 m (detalle solo donde llega la luz; chequeo de brillo legible en celular); lugar que ya no existe desde fotos viejas (**lo supuesto se pinta de rosa**; cámara donde estaba el fotógrafo; foto y render lado a lado); algo que se rompe (cuerpos rígidos con pesos reales, vista gris primero, chequeo numérico "nada se mueve antes del golpe", cámara lenta al 20 % en el contacto, hornear la simulación); escena jugable (avisar en la primera línea si es película o juego a 60 fps: GLB + Three.js, hornear texturas procedurales porque no sobreviven la exportación). |
| Costo de render | `segundos × 24 × s por frame`: 10 s a 12 s/frame = 48 min; 60 s a 60 s/frame = 24 h. Guardar frames sueltos (`-o //frames/f_ -a`) para no perder todo si se cae en el frame 700. |
| Cuándo falla | Manos y caras realistas, topología limpia, objetos flotando (benchmark de octubre con 13 agentes). "Se ve de plástico" → desgaste, bordes irregulares, luz más suave. |

## Técnicas reutilizables → TECHNIQUES.md
1. Tres atmósferas de un mismo set (nueva).
2. Lo supuesto se pinta de otro color (reconstruir un lugar con honestidad) (nueva).
3. Método §G: tarjeta de 6 líneas + "quién lo revisa" + check.py.

## Nota 3D: three-physics vs Blender
- El `check.py` (huecos, cruces, tamaños, encuadre, nombres) es aplicable tal cual a `templates/three-physics`: hoy tiene revisión de contacto en el bake; faltan cruces, tamaño real y "dentro de cámara".
- La regla "película o juego en la primera línea" es nuestra misma separación: Three.js para lo determinista en el navegador, Blender para lo que se renderiza minutos por frame y entra como `<video>`.
