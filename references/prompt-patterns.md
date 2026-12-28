# Patrones de prompt que funcionaron (tendencia Opus 5.5, sep-2026)

Fuente: hilo de @0xMovez ("The prompt is 10% of the video. The other 90% is the harness") y el dataset github.com/athemeroy/awesome-opus-5-5-videos.

1. **Showreel de una línea** (prueba el motor, no la idea): "make a dynamic 15-second motion graphics video that shows what an incredible motion designer you are, like it's your showreel for a résumé. go all out." — "showreel" fija un género con reglas conocidas (cortes rápidos, una técnica por plano). Peligro: "contagio de brief", todos se parecen.
2. **Marca**: URL del producto + "usa capturas, logo y assets reales" + "debe tener música". Nunca redibujar la UI de memoria.
3. **Referencia**: un frame, un video o una galería propia → primero style_guide.md y shotlist.md, después código. Nombrar un estilo supera describirlo.
4. **Spec de estados (XML)**: <inputs> <direction> <structure> <build> <gotchas> <start>. "Una forma que nunca corta": un solo contenedor que se transforma de estado en estado, guiado por un cursor, último frame = primero (loop).
5. **Historia en vez de técnicas**: "energía de showreel, pero cuenta una historia de X a Y; sorpréndeme con el storyboard".
6. **Brief de director** (9.500–19.000 caracteres): logline, referencias, herramientas y keys, biblia de personaje, beat sheet, texto en pantalla, puertas de flujo, bucle de crítica, entregables. Subagentes por capítulo con un ANIMATION_GUIDE.md común.
7. **Generar y calcar**: un modelo de video (Seedance/Kling/Veo) da la física base; el código redibuja encima con un look propio y consistente.

Esfuerzo: medium para arreglos, xhigh para piezas nuevas, max cuando los 3 primeros segundos cargan un lanzamiento. "go all out" funciona como multiplicador.

## Más patrones (dataset athemeroy/awesome-opus-5-5-videos, CC BY 4.0 — reescritos, no textuales)
8. **Pedir insumos primero** (patrón del ad de Hooklab): el prompt empieza con la lista de insumos que el agente debe pedir; si falta algo, pregunta en vez de inventar. Planea por compás, SFX en los picos medidos, revisa ≥20 frames antes del render.
9. **Leer el producto antes de mostrarlo:** "lee el repo/la landing y enumera 3 capacidades demostrables; cada plano = una frase + su evidencia de UI real; prohibido inventar funciones, métricas o testimonios". El humano fija qué abre cada segmento.
10. **La librería de componentes como fuente de assets:** apuntar a los componentes reales de la plataforma (21st.dev, design system propio) en vez de redibujar.
11. **El workspace también es input:** una carpeta de serie con voz, reglas de subtítulos, firma y estilo; así un prompt corto hereda todo (lo que hace nuestra skill + brand kit).
12. **Revisión multiagente:** por ronda, 2 agentes revisores priorizan problemas y 1 corrige, con respaldo y rollback; meta 8/10 por elemento.

**Estadística clave:** el largo del prompt no predice el resultado (172 a 17.664 caracteres en casos exitosos). Diferencian los insumos ocultos (repo, UI real, referencia de video, skills) y 2–4 rondas humanas. En promos de producto dominan Remotion y HyperFrames.
