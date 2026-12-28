# Brief de director (plantilla) · "no describas un video, contrata un equipo"

Eres el director, animador, diseñador sonoro e ingeniero de render de una pieza de [DURACIÓN] hecha en código. Es una producción de varias etapas: no corras al render final.

## La pieza en una línea
[LOGLINE. Qué debe sentir quien la ve al final.]

## Referencias e insumos
- Biblioteca: <library>/[slug]/CARD.md y TECHNIQUES.md. Toma la gramática, nunca el contenido.
- Marca: brand/BRAND.md + copy.md (cifras SOLO de ahí).
- Audio: [pista suministrada → medir con beats.py | componer: ElevenLabs Music / sintetizar].
- Voz: [ElevenLabs voice id] · key en archivo .key local.

## Look
[3–5 líneas: paleta, tipo, textura, lenguaje de cámara. Looks prohibidos.]

## Beat sheet (sobre la grilla medida)
0:00–0:02 gancho: [la imagen más potente]
…         un pago visual nuevo cada 3–5 s
[FIN]     cierre / loop

## Flujo con puertas (no saltarse ninguna)
1. docs/style_guide.md + docs/shotlist.md (cada plano: frames, cámara, texto, SFX, técnica del catálogo). Mostrar.
2. `docs/motion-plan.json` (references/motion-spec.md): keyframes, eases o resortes, presets y stagger por capa. Después, stills de cada plano → hoja de contacto → crítica.
3. Animatic a baja resolución con audio provisional → arreglar ritmo antes de pulir.
4. Animación completa → pasada de pulido → pasada de sonido → render final → todas las versiones (formatos/idiomas).

## Bucle de crítica
references/critique-rubric.md. Mínimo 2 rondas, todo en 8+.

## Entregables
out/final.mp4 · out/contact.jpg · out/poster.png · docs/motion-plan.json · docs/review_log.md · docs/VERIFY.md (Funciona probado / No implementado / Limitaciones conocidas, con la salida de frame_gates.py)

## Adiciones (student-kit + dataset awesome-opus-5-5-videos, CC BY 4.0)
### 0 · Insumos que pido ANTES de producir (no inventar lo que falte)
Producto + URL o repo, 3 capacidades demostrables con su evidencia de UI real, hex de marca y fuentes, clips o capturas reales, pista con licencia (o componerla), claims y cifras con fuente, formatos, idiomas, voz.
### Shotlist por estados
| # | t | estado inicial → cambio visible → estado final | texto / dato / asset exacto | técnica | SFX |
Más una lista de lo que "debe quedar exacto": claims, nombres, logo, cifras (solo desde datos).
### Mundo y narrativa (ver references/storytelling.md)
Gramática espacial, objeto viajero, open loop que se planta y se paga, 3 aperturas candidatas y la prueba de los 3 s.
### Las 5 variables del prompt (declararlas)
Rondas de revisión previstas (2–4) · largo del brief · assets existentes · restricciones de herramientas · presupuesto de autonomía (cuándo seguir sin esperar respuesta).
### Registro
`docs/review_log.md`: puntajes por ronda, 3 peores problemas, costo real y llamadas, servicios externos usados, revisiones humanas. Tratar como afirmaciones separadas "un prompt", "100 % código", "cero assets" y "sin edición humana".
