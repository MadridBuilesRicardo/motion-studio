# Ficha · yt-hexmos-livereview-blender

- **Fuente:** artículo https://journal.hexmos.com/product-hunt-demo-video-blender-claude-render-farm/ (método) + video embebido https://www.youtube.com/watch?v=QDKi2aRWRJo ("Why AI-Generated Code Needs Risk-Aware Code Review", Hexmos/LiveReview, 15-oct-2026)
- **Duración / formato:** 219.5 s · 1920x1080 @ 30 fps · VO en inglés + música. El artículo habla de 4:34 (8.229 frames); el de YouTube dura 3:39: es otro corte, no sé cuál fue el de Product Hunt.
- **Cortes detectados:** 39 (plano medio 5,5 s)
- **Ingerido:** frames/, cuts/, strips/, contact.jpg, beats.json, transcript.md. Por ser largo, miré la hoja de contacto y la transcripción completa; no revisé cada tira.

## En una línea
Explicativo de producto (code review por riesgo) hecho en Blender por un equipo chico con Claude escribiendo todo el `bpy`: una ciudad entera generada por scripts donde cada idea es una metáfora física (cinta de MRs que entra a una caja PRODUCTION, dos tiendas que compiten, tres obras en construcción, una torre de 3 pilares que se cae sin "inspección"), con un personaje con mocap real; a los 139 s pasa a grabaciones de la UI real.

## Método que enseña (artículo, con cifras del autor)
| Tema | Qué hicieron |
|---|---|
| Escena como script | Nada se edita a mano en el `.blend`: scripts de Python generan la ciudad, cada calle, edificio y valla; el `.blend` es un artefacto de build y todo vuelve desde git. Claude conectado a Blender por `mcp-for-blender` escribe el `bpy`. |
| Movimiento humano | "Si se mueve como humano, se busca; si es código, lo escribe el LLM": personaje rigueado en Mixamo (65 huesos, 5 marcadores), 78 clips de mocap; Claude escribió un secuenciador `perf.then("Hard Landing", to=50, speed=1.3, blend=6)` que encadena clips y cose el root motion. |
| **Sonda de pie (gate)** | El personaje hizo "moonwalk" 6,5 m sin que nadie lo notara en el viewport. Solución: un rayo hacia abajo desde el dedo más bajo cada 3 frames, que marca pies flotando o hundidos; `check_support.py` corre antes de cada render. Encontró un salto de 22 cm, un pie en el aire y un giro de 4 m alrededor de un eje equivocado. La corrección mide por frame (`toe=0.05, limit=0.35`) en vez de predecir. |
| Revisión | Copias de revisión con el número de frame quemado en la esquina ("f1201 se ve mal"). Borrador a 360p ≈ 0,33 s/frame (película entera ~10 min) quitando ray tracing en pantalla, motion blur y bajando muestras 24→8. |
| Render final | EEVEE 1080p 10–22 h la película; Cycles ~7 días por pasada en una GTX 1650. Granja de 4 laptops con Flamenco + Tailscale + Samba: fracasó (subida de 0,65 MB/s, el `.blend` de 115 MB tardaba 6 min en abrir; 3 workers más lentos que 1). Funcionó SheepIt (granja comunitaria por puntos): paquete hermético verificado (descomprimir en carpeta limpia y renderizar 1–2 frames), y al bajar: integridad del zip, número exacto de frames, PNG que decodifican, ningún frame negro. |

## Ejemplos analizados (del video)
| t (s) | Qué se ve | Técnica |
|---|---|---|
| 0–12 | Cinta de MRs verdes y rojos que entran a una caja "PRODUCTION"; valla con contador 49 → 284 | Metáfora física con cifra en una valla |
| 13–35 | Vallas blancas en la ciudad con la frase de la VO ("More interconnections,", "Customers walk away over: Downtime") | Texto en vallas del mundo |
| 38–56 | Torre de 3 bloques: INSPECTION abajo, ENGINEERS' CONFIDENCE, CUSTOMER CONFIDENCE; sin la base se cae | Pila de causas |
| 60–75 | Dos tiendas: "Ships without inspection" vacía vs. "Inspects every change" con fila de gente | Comparación lado a lado en el mundo |
| 75–110 | Tres obras: SITE A "Human only", SITE B "Agent only" (edificio torcido), SITE C "Risk-aware review"; pilares SAME HEADCOUNT / MORE RESULTS / BETTER PRODUCT | Tres opciones como tres lugares |
| 121–139 | Valla de Meta; contadores 98 % / 33 % / 33 % sobre la cinta con "HIGH RISK" | Cifra de terceros en el mundo |
| 139–205 | Grabaciones de la UI real (LiveReview, Livi, CI gates, MCP) con tarjetas de lista de funciones | Corte a UI real |
| 205–219.5 | Personaje en una azotea, valla final con logo y URL | Cierre |
| todo | Subtítulo palabra clave en negrita amarilla, abajo al centro | Karaoke de la VO |

## Técnicas reutilizables → TECHNIQUES.md
1. Metáfora física en un mundo 3D con el texto en vallas (nueva).
2. Tres opciones como tres lugares (nueva).
3. Método §G: escena como script + sonda de pie como gate + borrador rápido.

## Nota 3D: three-physics vs Blender
- **Three.js alcanza para casi todo esto:** ciudad de cajas con texturas de ventanas, vallas con texto HTML/canvas, cinta transportadora y pila que se cae (eso es justo Rapier horneado de `templates/three-physics`), y su estética es baja (EEVEE sin ray tracing). La parte que de verdad pide Blender es el **personaje con mocap** (rig de Mixamo, mezcla de clips); en Three.js se puede cargar un GLB de Mixamo con `AnimationMixer`, pero hay que portar la sonda de pie.
- **Para nosotros:** la sonda de pie es un gate que nos falta para cualquier cosa que toque el piso (el celular de three-physics ya tiene "revisión de contacto"; extender a personajes).
- 🚫 personaje: usan un modelo de un personaje con derechos de autor (Spider-Man de Sketchfab); nunca en hackü.

## Lo que la hace de alto nivel (y lo que no)
- Cada frase de la VO tiene un objeto físico que la dice; un argumento abstracto se vuelve un lugar.
- Débil: el render es básico (EEVEE, luz plana) y el ritmo es lento (planos de 5–6 s); el valor está en el método y en las metáforas.
