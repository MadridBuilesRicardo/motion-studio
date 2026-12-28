# Gauntlet · quien construye no califica

Adaptado de echris6/motion-video-kit (MIT), que lo sacó de somethingbig.ai/gauntlet-loop. Complementa `critique-rubric.md`: la rúbrica dice QUÉ mirar; esto dice QUIÉN mira y cómo se verifica.

## Por qué
El agente que construyó el video lo mira con sus intenciones: ve lo que quiso hacer, no lo que quedó. En el caso de estudio del kit, ~10 de 36 s estaban congelados y ninguna autocrítica lo marcó. Un crítico nuevo, que solo ve el render, sí.

## Reglas
1. **Meta y listón antes de construir:** brief + referencias + qué es "listo" (rúbrica 8+ y los medidos de `critique-rubric.md §2b`).
2. **Partes mejorables por separado:** cada escena difícil, componente (UI, 3D, logo), transición y la mezcla de audio.
3. **Crítico nuevo en cada ronda:** un subagente (Agent tool, `general-purpose`) que no participó. Recibe SOLO:
   - la ruta del MP4 (no capturas elegidas por nosotros);
   - el brief y las palabras textuales del usuario/cliente;
   - las fichas de referencia (`video_references/<slug>/CARD.md`) o sus rutas;
   - en verificación, el reporte del crítico anterior.
   Nunca le pases tu razonamiento ni la lista de "lo que arreglé": tiene que encontrarlo solo.
4. **Juzga píxeles y mediciones:** el crítico extrae sus propios frames (`critique_sheets.sh`, tiras densas en cada transición) y lee `report.txt` (congelado, LUFS, negros).
5. **Arregla primero el hueco más grande.** Una apertura débil no se compensa con un buen final.
6. **Verifica, no supongas:** la ronda siguiente usa OTRO crítico nuevo que marca cada punto previo como ARREGLADO / PARCIAL / SIGUE, y busca regresiones (un arreglo suele romper otra cosa: z-order, un texto que ahora choca).
7. **Parar** cuando se cumple el listón, cuando lo que queda es sub-frame o cosmético, o cuando el usuario diga. Normalmente 3–5 rondas; mínimo 2.
8. **Ledger** en `docs/review_log.md`: ronda → artefacto → hallazgos top del crítico → cambios → medido antes/después (p. ej., congelado 10 s → 6,5 → 1,1 → 0,7). Es la prueba de oficio para el cliente.

## Tipos de ronda
| Ronda | Artefacto | Foco del crítico |
|---|---|---|
| Storyboard | shotlist + frames sueltos | cronología, lógica de negocio, veracidad, variedad de composiciones |
| Componente | render aislado (stills + 3–4 s) | materiales, cámara, legibilidad, choques, pops, qué información aporta |
| Film completo | render entero con audio | quietas, espacio vacío, transiciones, choques de texto, ritmo, claridad en mute, audio |
| Verificación | render nuevo + reporte anterior | estado punto por punto + regresiones |

## Prompts (llenar `<>` y lanzar como subagente nuevo; en español)

### Crítico de film completo
```
Eres un crítico de motion independiente y duro. NO hiciste este video: juzga píxeles renderizados y audio medido, no intenciones.

Artefacto: <ruta.mp4> (<dur> s, <WxH>, <fps> fps, con audio). <Qué es la marca y qué vende el video.> Marca: <paleta hex>, <tipografía>.
Criterios del cliente (obligatorios, textuales): <pegar feedback literal>.
Listón: films de lanzamiento premium. Referencias: <rutas CARD.md o descripción>.

Método: corre `bash ~/.claude/skills/motion-studio/scripts/critique_sheets.sh <ruta.mp4> <dir_scratch> <t1,t2,...>` (tiempos de cada transición) y MIRA contact.jpg, phone.jpg y cada strip. Lee report.txt (tramos congelados, LUFS por segundo). Puntúa con ~/.claude/skills/motion-studio/references/critique-rubric.md.

Reporte (máx. 900 palabras), también en <ruta_reporte.md>:
1. Por escena: rango de tiempo, qué hay, % de cuadro vacío, cuántos segundos le sobran, problemas ordenados.
2. Defectos de layout y transición con timestamp.
3. Puntajes de la rúbrica (1–10) con una línea de justificación cada uno.
4. Los 6–8 cambios de mayor impacto, concretos e implementables.
Sin relleno.
```

### Crítico de verificación
```
Eres un crítico independiente; NO hiciste este video. Artefacto: <render nuevo>. Reporte del crítico anterior: <ruta>. Los tiempos se movieron ~<x> s (<mapa nuevo de secciones>).

Genera tus propias hojas con critique_sheets.sh. Para cada punto del reporte anterior: ARREGLADO / PARCIAL / SIGUE, con timestamp. Luego lista defectos NUEVOS (frames glitch, solapes, texto cortado, frames de transición torpes). Revisa el golpe de audio en <t>.

Reporte (máx. 500 palabras) en <ruta>, terminando en ENTREGAR u OTRA PASADA (máx. 3 arreglos).
```

### Crítico de componente
```
Crítico visual independiente; no construiste esto. Artefacto: <ruta prueba.mp4> (<dur> s). Componente <UI/3D/logo> para un video de <marca> (paleta <hex>, <tipografía>). Debe comunicar: <una frase>. Reemplaza a <versión anterior y por qué se rechazó, en palabras del cliente>.
Extrae frames cada 0,1 s y nativos en <tiempos>; recorta detalles (uniones, legibilidad de rótulos, pines sobre lo que nombran, choques, pops).
Reporte (máx. 450 palabras) en <ruta>: veredicto MANTENER / REVISAR / RECHAZAR; defectos por severidad con timestamp y región; los 3 arreglos de mayor valor implementables en código.
```

### Crítico de storyboard
```
Revisa este shotlist de <dur> s para <marca>. No lo escribiste. ¿La cronología coincide con cómo funciona el producto real? ¿Cada afirmación es verificable (cifras solo de copy.md/data.json)? ¿Cada plano tiene composición y trabajo distintos? ¿Qué planos son relleno? ¿El CTA es inconfundible en mute? Devuelve problemas ordenados y un arreglo concreto por cada uno.
```

## Límites honestos
Declara en la entrega qué se midió y qué se escuchó, y si la revisión fue muestreada o exhaustiva. El modelo no escucha: el audio se valida por señal y por una persona.
