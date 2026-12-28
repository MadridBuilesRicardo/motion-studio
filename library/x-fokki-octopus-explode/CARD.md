# Ficha · x-fokki-octopus-explode

- **Fuente:** https://x.com/0x_fokki/status/2116289885870981296 (pulpo robot que se desarma, Three.js, 30-oct-2026, 699 k vistas)
- **Duración / formato:** 25.0 s · 1920x1080 @ 60 fps · música ~100 BPM, sin voz
- **Cortes detectados:** 0 (una sola toma de pantalla de una app web en tiempo real)
- **Ingerido:** frames/, contact.jpg, strips/my_a.jpg, beats.json
- **Método declarado (post):** "una imagen fijó el look; cada pétalo, lente y eslabón es código Three.js". El resto del texto está cortado (t.co); no hay prompt.

## En una línea
Un modelo 3D de pulpo robot blanco y naranja (estilo producto industrial, fondo crema) que pasa por 8 estados con nombre — JETTING, HOLDING, OPTICS OPEN, MANTLE OPEN, ARM R2 APART, BEAK OPEN, TEARDOWN, DEPARTING — y en cada uno se abre una parte distinta mientras la cámara orbita. Alrededor, una interfaz tipo consola de ingeniería con gráficos y medidores.

## Gramática
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | Un estado cada ~2,5–3,5 s (rótulo abajo-izquierda en naranja): JETTING 0–3.5, HOLDING ~3.5–5, OPTICS OPEN ~5–6.5, MANTLE OPEN ~6.5–8, ARM R2 APART ~9–11, BEAK OPEN ~13–14, TEARDOWN ~15–19, DEPARTING ~22–25. Entre estados vuelve a HOLDING (armado). |
| Transiciones | Ninguna: una toma. El "corte" es el cambio de estado del objeto. |
| Cámara | Órbita continua alrededor del modelo con cambios de altura: de lado (nado), 3/4 arriba, cenital desde abajo para el pico (13–14 s), alejamiento en TEARDOWN (17–19 s, el modelo se hace chico con anillos guía). |
| Easing / física | Despiece por sub-ensamble: la cúpula del manto se levanta y se abre en gajos (6.5–8 s); los eslabones de UN brazo se separan a lo largo de su propia curva, espaciados como cuentas (9–11 s); en TEARDOWN todas las piezas se separan radialmente un poco a la vez y vuelven. Los tentáculos ondulan siempre (onda senoidal por segmento). Movimiento suave sin rebote. |
| Tipografía | Mono chica en paneles; rótulo de estado en naranja MAYÚSCULAS. |
| Composición | Objeto al centro sobre crema con sombra de contacto suave; paneles laterales de datos a izquierda y derecha (HUD). |
| Color / textura | Blanco mate, gris oscuro y un naranja (#ff5a1f aprox.); materiales tipo plástico/porcelana con ambient occlusion; no hay vidrio ni metal pulido. |

## Técnicas reutilizables → TECHNIQUES.md
1. Despiece por estados con nombre (nueva).
2. Brazo que se desarma a lo largo de su curva (nueva).

## Nota 3D: three-physics vs Blender
- **Con `templates/three-physics` (Three.js) sí se puede, y es justo su terreno:** materiales mate, geometría hecha en código (cilindros, esferas, toros), despiece como función pura de t por pieza (`offset_i(t)` a lo largo de una normal o de la curva), órbita de cámara horneada, sombra de contacto. La física de Rapier no hace falta: el despiece es cinemático.
- **Necesita Blender:** si el producto es de vidrio o metal pulido (ver x-elvar-glass-octopus), o si se quiere profundidad de campo y GI reales.
- Para hackü: "el producto se abre y muestra sus módulos" con el celular de three-physics (marco → pantalla → capas de UI), sin el HUD de ingeniería.

## Lo que la hace de alto nivel
- Cada estado muestra UNA parte, con nombre: el despiece se entiende como explicación, no como explosión.
- Coherencia de material y paleta (3 tonos) en cientos de piezas.
- 🚫 hackü: los paneles de datos son HUD; tomar solo el objeto y los estados.
