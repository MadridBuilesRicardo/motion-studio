# Ficha · x-0chob-supercar-models

- **Fuente:** https://x.com/0chob/status/2130723847787712981 (mismo prompt "un superauto rojo vuelve a casa en Nochebuena, Three.js, 20 s" en ChatGPT-6.3 Astra vs. Claude Opus 5.6, 9-dic-2026, 451 k vistas)
- **Duración / formato:** 20.0 s · 720x900 (dos 16:9 apilados: arriba Astra, abajo Opus) @ 24 fps · música, sin voz
- **Cortes detectados:** 1 (8.1 s, solo en una mitad)
- **Ingerido:** frames/, contact.jpg, strips/, beats.json
- **Ojo:** es un post de comparación de un tercero; no sé si es el primer intento de cada modelo ni si se editó. Lo uso para calibrar qué hace que Three.js parezca real, no para juzgar modelos.

## En una línea
Mismo guion en los dos: bosque nevado → túnel con guirnaldas → puente hacia una ciudad con un árbol de Navidad y fuegos artificiales. El de arriba se ve como cine y el de abajo "como PS2", y la diferencia no es la geometría sino la atmósfera y la luz.

## Diferencias concretas (mismo plano, mismo segundo)
| Aspecto | Arriba (se ve real) | Abajo (se ve juego viejo) |
|---|---|---|
| Atmósfera | Niebla densa con profundidad, nieve cayendo, conos volumétricos de los faros (0–4 s) | Sin niebla: el cielo y los árboles se cortan nítidos contra el fondo |
| Luz | Sombras suaves del auto, rebote rojo de las luces traseras en la nieve y la carretera, bloom fuerte en guirnaldas | Luz plana; el humo del escape rosa saturado como bolas opacas (0–8 s) |
| Color | Tonemapping cinematográfico (negros azulados, altas cálidas) | Colores puros sin curva; nieve azul-violeta lisa |
| Cámara | Sigue al auto con balanceo y leve derrape; motion blur en guirnaldas del túnel (8–12 s) | Cámara rígida pegada atrás, sin blur |
| Ciudad | Silueta con miles de ventanas a varias distancias, reflejo en el agua | Rectángulos con texturas de ventanas repetidas, agua plana con manchas |
| Detalle | Pocos objetos pero con niebla y luz | Más objetos (puente, arcos) sin luz que los asiente |

## Técnicas reutilizables → TECHNIQUES.md
1. Atmósfera que salva el 3D (nueva).

## Nota 3D: three-physics vs Blender
- **Three.js puede dar el de arriba:** `scene.fog` exponencial, partículas de nieve con semilla, conos de faros con `SpotLight` + malla de cono aditiva con gradiente, `UnrealBloomPass`, `ACESFilmicToneMapping`, sombras suaves (VSM, como ya usa three-physics), reflejo de carretera mojada con `roughness` baja + `envMap`, grano común. Todo determinista si el ruido es función de t.
- **Blender:** volumetría real, cáusticas, follaje y nieve con millones de instancias. Para un plano "mundo" del estilo cine, sigue siendo mejor el metraje generado o Blender.

## Lo que la hace útil
- Es un A/B controlado: muestra que "lo barato" de un 3D en código es la falta de niebla, tonemapping y bloom, no la cantidad de polígonos.
