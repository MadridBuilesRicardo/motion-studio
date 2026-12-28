# Rúbrica de crítica · el bucle que separa un video "mid" de uno de nivel

Mira los frames como un director de motion exigente, no como el autor orgulloso. Opus lee imágenes: úsalo.

## 1 · Generar las hojas
`scripts/critique_sheets.sh out/video.mp4 out/critique 3.4,12.2,15.0` → contact (2 fps), phone (360 px), strips de 12 frames en cada transición, loop, report (negros, LUFS, pico).
En HyperFrames, además: `npx -y hyperframes@0.10.79 snapshot --at ...` y `npx -y hyperframes@0.10.79 check`.

## 2 · Puntuar 1–10 (todas deben llegar a 8+)
| Criterio | Qué es un 8+ |
|---|---|
| Gancho | En los primeros 2 s hay una imagen concreta e intrigante; nada de título centrado sobre degradado |
| Legibilidad en celular | Todo texto se lee a 360 px de ancho; contraste AA |
| Calidad de movimiento | Resortes/eases con peso; nada se "desliza" lineal; salidas más rápidas que entradas; sin frames muertos |
| Variedad | Algo nuevo cada 2–4 s; ningún tipo de transición/entrada se repite más de 2 veces |
| Composición y profundidad | 3 capas mínimo, dos focos, uso de bordes; nada tapado por accidente |
| Fidelidad de marca | Colores, fuentes y componentes exactos del sistema de marca |
| Sincronía de sonido | Cortes y golpes sobre beats/downbeats medidos; motivo sonoro propio; −14 a −16 LUFS sin saturar |
| Ritmo | Sin silencios ni pausas muertas (salvo que el brief lo pida); energía sostenida o creciente |

## 2b · Listón medido (de motion-video-kit; no se entrega sin esto)
| Chequeo | Meta | Cómo |
|---|---|---|
| Tiempo congelado | ≤ ~1 s por cada 30 s; ninguna quieta > 0,6 s salvo el CTA final (1,5–2 s con deriva suave) | `report.txt` de `critique_sheets.sh` (umbral `FROZEN_TH=0.35`) |
| Quietas de lectura | Solo en los frames que cargan el mensaje; aun ahí, push lento de 3–5 % | contact + report |
| Loudness | −14 LUFS piezas enérgicas · ~−16 calmas · TP ≤ −1 dBFS; LRA ≥ ~3 LU si es enérgica (una pared plana suena a stock) | `report.txt` |
| Música viva hasta el final | Sin intro casi muda ni caída antes del logo | loudness por segundo en `report.txt` |
| SFX vs música | ~+3–4 dB en la banda propia de cada efecto sobre la mezcla solo-música; en 2–8 kHz nunca más de ~4 dB | `scripts/mvk/solve-sfx-gains.py` |
| Sujeto principal | Ocupa 60–85 % del cuadro útil en planos de feature; nada de tarjeta chica flotando en un campo vacío | contact |
| Frame 0 | Composición terminada, no una palabra a medio entrar | primer frame |
| Relevo entre escenas | El objeto que se hereda está en los MISMOS píxeles en el último frame de A y el primero de B | strip de la transición |
| Claridad en mute | Al final, alguien nuevo sabe qué hace la marca y cuál es la acción; CTA legible en celular ≥ 1,5 s | phone.jpg |

Rechazos reales de clientes (del kit), úsalos como alarma: "muy básico: imagen, luego video, luego texto", "se desperdicia mucho espacio", "partes que se quedan demasiado", "no está espaciado igual", "la primera imagen es muy oscura", "la música no encaja", "los SFX suenan poco profesionales".

## 3 · Cazar específicamente (errores que YA nos pasaron)
- Texto encimado durante intercambios de línea (máscara más alta que el texto + yPercent → usar px = alto de la máscara, y salida → entrada secuencial).
- Un frame vacío a mitad de una transición (la escena entrante empieza tarde).
- Corte por coincidencia desalineado (medir en píxeles el elemento antes de hacer el zoom).
- Texto que se parte en 3 líneas en otro idioma/formato; métricas pegadas a otros elementos.
- Etiquetas en esquinas, marcos, glow en UI, degradados morado-azul, liquid glass, "// 03", texto palabra por palabra en todas las escenas.
- Todo entrando con fade + y:30. Mismo ease en todo. Blobs difusos de fondo "de IA".
- Traducciones que parecen no traducidas (palabras idénticas entre idiomas).

## 3b · Chequeo anti piloto automático
Compara contra `TECHNIQUES.md §F` (gramática por defecto de Opus). Si el video tiene 3+ rasgos (reveal a ~1.9 s, placa final quieta de 2 s, punto de color como protagonista, ráfaga de palabras al medio beat, HUD metatécnico, iris de anillos, el video hablando de sí mismo), está en piloto automático: rompe estructura y contenido antes de pulir.

## 4 · Registrar y corregir
Anotar en `docs/review_log.md`: puntajes, los 3 peores problemas con timestamp, qué se cambió y el antes/después medido. Corregir, re-renderizar solo lo afectado, repetir. Mínimo 2 rondas; entregar solo con todo en 8+.
**La puntuación que cuenta la pone un crítico nuevo, no quien construyó** → `references/gauntlet.md` (prompts de film completo y de verificación ARREGLADO/PARCIAL/SIGUE). La autocrítica sirve para iterar rápido entre rondas, no para aprobar.

## 5 · Leer las tiras (firmas de defecto) — del student-kit
- Salto grande seguido de varios frames casi iguales = ease cargado al inicio o parada muerta.
- Un movimiento que se detiene y otro que arranca = dos gestos que debían ser uno.
- Un frame distinto de sus dos vecinos = pop.
- Validar cada chequeo contra un caso que sepas que falla. Verificar SIEMPRE el render ensamblado, no secciones sueltas. Escuchar ≠ analizar la señal.
- Grilla de 4–7 keyframes por escena para cazar duplicados, burbujas desalineadas y texto fuera de caja (dataset: @pivi___).

## 6 · Medir la sincronía (no a ojo)
`node scripts/kit/analyze-reference.mjs <video> <out> --bpm B --phase P` con la grilla medida del AUDIO FINAL (`beats.py` sobre la mezcla/música del video, no sobre la pista original si fue empalmada). Criterio: cortes y golpes a ±35 ms del beat o medio beat; la luminancia debe alternar por capítulo. Con voz en off: `node scripts/kit/validate-beat-sync.mjs` (cada escena declara `data-anchor` con la frase exacta).

## 7 · Gates extra antes del render final (dataset awesome-opus-5-5-videos, CC BY 4.0)
- **Muestra del tramo más difícil:** renderiza primero los 2–4 s más complejos y revisa 12–24 frames contiguos (oclusiones, límites de texto, loop).
- **Determinismo (gate automático):** `scripts/frame_gates.py determinism <proyecto> --at <transiciones>`. Mismo t por tres caminos de seek = PSNR ≥ 60 dB (idealmente inf). Si falla: estado acumulado, `fromTo` sin `immediateRender:false` o dos tweens peleando la misma propiedad.
- **Paridad MP4 ↔ composición (gate automático):** `scripts/frame_gates.py parity <proyecto> <mp4> --at <mismos t>`. SSIM ≥ 0,97 en el frame N y mejor que N±1. Si gana un vecino, hay corrimiento de timing; si nada coincide, el render secuencial difiere del seek (estado dependiente del camino), el render es viejo o falta un asset. El render recorre los frames en orden, así que un defecto de camino aparece en el MP4 aunque el snapshot salga bien.
- **Cifras solo desde datos:** todo dígito en pantalla o en la voz debe existir en `copy.md`/`data.json`; si no, vuelve a corrección.
- **Pronunciación no verificada:** el modelo no escucha su TTS. Marca "pronunciación no verificada" y pide a una persona escuchar marcas, siglas y cifras en cada idioma antes de publicar.
- Entregable: `VERIFY.md` junto a `review_log.md` (puntajes, problemas, costo/llamadas, servicios usados). `VERIFY.md` tiene tres secciones obligatorias:
  - **Funciona (probado)**: solo lo que pasó un gate (salida pegada) o una revisión con frames citados.
  - **No implementado**: lo que pidió el brief y no está, dicho tal cual.
  - **Limitaciones conocidas**: fallas aceptadas con su porqué (p. ej. un hallazgo de un gate justificado como falsa alarma).

## 8 · Mezcla de SFX (de motion-video-kit, rechazos reales de clientes)
- **Fuentes limpias:** librería (Mixkit, SFX de HyperFrames) suavizada con `scripts/mvk/soften-sfx.sh` (HP ~150–220 Hz, LP ~6,5–11 kHz, fades sin clic). SFX de IA solo generando varios candidatos y filtrando con `scripts/mvk/sfx-candidates.py` (rechaza >50 % bajo 150 Hz, >40 % sobre 6 kHz, whooshes > 0,8 s). Barridos y ticks sintetizados con senos: rechazados.
- **Nivel por evento en su propia banda** contra un render solo-música: `scripts/mvk/solve-sfx-gains.py musica.mp4 events.json 3.5 4`. El loudness de banda completa no sirve: los efectos casi no lo mueven y aun así un tick puede saltar 12–17 dB en 2–8 kHz.
- Sonidos repetidos con el mismo nivel (si el solver colapsa uno porque la música bajó, iguálalo a mano). Sonidos a < 0,15 s entre sí: ×0,6 para que no se apilen. Ningún efecto con pico > ~6 dB sobre el pico local de la música (8 dB un golpe firma).
- UI: clics solo en clics reales, pops en pines/badges, un chime suave en la confirmación. Un whoosh suave por transición real, no por cada movimiento.
- Si la música resuelve en el logo, no agregues sting aparte (choca de tonalidad) ni cortes la música antes del logo.
- Entrega siempre una versión solo-música y, ante una queja ("ese whoosh"), revisa primero si está en la música.
- Un cambio por ronda, nombrado por timestamp: entre "no se oye nada" y "insoportable" hay pocos dB.
