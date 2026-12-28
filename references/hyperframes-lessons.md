# Lecciones de producción HyperFrames (proyecto "Qué es hackü", sep-2026)

Pipeline probado: fuente única por formato (tools/src/src16x9.html) + timeline.js compartido + tools/build.py → sub-composiciones <template> + constantes por formato (k16x9.json) + diccionarios i18n por nodo de texto + mezcla de audio por idioma. Ver ~/Desktop/projects/Cloudflare/hacku-que-es-video/video/tools/.

- Raíz de sub-composición: seleccionar con `[data-composition-id="sN"]`, no `#sN` (el runtime no conserva el id interno). El host también lleva ese atributo: para estilos de fondo usar `.scene[data-composition-id="sN"]`.
- Rutas de assets relativas a la raíz del proyecto (`assets/...`), nunca `../`.
- `lint` exige el registro `window.__timelines` en línea (no en .js externo) → generar por build.
- Hook de seguridad bloquea `innerHTML`: usar `cloneNode`/`createElement`.
- Intercambio de líneas en máscara: mover en px = alto de la máscara (no yPercent) y hacer salida → entrada secuencial.
- Corte por coincidencia: medir el elemento real en un frame (detectar su borde por color) y calcular escala + x/y para aterrizar exacto.
- Transición con paneo: la escena entrante debe entrar mientras sale la anterior (sin frame vacío).
- Música de ElevenLabs Music ignora el plan de secciones: editar con ffmpeg y empalmar SIEMPRE en un beat (offset múltiplo del periodo) o se oye el salto.
- ElevenLabs: la key restringida no permite listar voces (401) pero sí TTS/Music/SFX/Voice Design. La voz lee mal marcas y siglas ("hackü" → "yakiu", "IA" en PT) → no decirlas o escribirlas completas.
- Duck de música: sidechaincompress con la voz; loudnorm −16 LUFS TP −1.5.
- `check` marca solapes intencionales: `data-layout-allow-overlap` / `data-layout-allow-overflow`.
- Revelado circular: clip-path circle desde un punto motivado (la burbuja, el hub), no desde el centro genérico.

## Lecciones importadas del hyperframes-student-kit (Nate Herk, MIT / pipeline permission) — bugs silenciosos que el lint no ve
- Toda timeline de subcomposición debe durar lo mismo que su slot: termina con `tl.to({}, {duration: SLOT}, 0)`; si es más corta, HF la oculta antes y aparece un frame negro. Diagnóstico: comparar `__timelines[k].duration()` vs `data-duration`.
- Los finales de tween deben caer en múltiplos de 1/fps: `expo.in` / `power4.in` hacen aliasing entre frames (saltos).
- `background-clip:text` puede salir invisible en la captura: verificar en el render o evitar.
- Con `<video>` en la composición, renderizar con `--workers 1` (con varios workers la capa de video sale negra). Enmarcar el video entre un póster JPG y un JPG del último frame.
- Clips a 24 fps (Kling, etc.) → recodificar a 60 fps all-intra (`-g 1`) para seek sin errores.
- Prefijos únicos en `<defs>` SVG de cada sección: `url(#id)` toma la primera coincidencia y una sección desmontada deja la escena vacía.
- Medir el layout una sola vez, antes de cualquier tween con `immediateRender`.
- Una propiedad movida por varios tweens se queda pegada al buscar hacia atrás → calcularla en un driver por frame (una sola autoridad por propiedad y ventana).
- HF recodifica el audio algo más bajo: remuxar el master final si hace falta. Para saltar por el MP4 en el navegador: `npx serve` (Range).
- `scripts/kit/preflight.mjs` antes de `lint`: detecta timeline no registrada, clave ≠ id, timeline vacía, falta `data-composition-src`, choques de `data-start`.
- `scripts/kit/music-grid.mjs` puede equivocarse de tempo (en musica.mp3 de "Tu asistente ahora vende" dio 136 BPM; el real es 105, validado por ajuste de grilla en banda completa y banda de bombo). Antes de planear sobre una grilla, compara `beats.py` vs `music-grid` con el test de ajuste (media del onset flux sobre la grilla con fase óptima); gana la de mayor ajuste.

- **`fromTo` dentro de la timeline aplica su `from` al construirse** (immediateRender). Con anillos de toque, "punch" de escala o swaps de texto, eso muestra el elemento (o lo esconde) antes de su tiempo. Usa `immediateRender:false` en todo `fromTo` que no sea una entrada desde opacidad 0. Los estados iniciales van con `gsap.set` fuera de la timeline (lint lo exige).
- **Zoom-through y medición de sincronía:** el pico de cambio que detecta el análisis es el último frame del zoom `expo.in`, 2–3 frames antes del cambio de escena. Adelanta el zoom unos 90 ms para que ese golpe caiga sobre el beat.
- **Morph de negro a blanco:** si el fondo cambia en 0,3 s mientras la pantalla se desvanece, pasa por un gris sucio. Cambia el color en 0,1 s y apaga el contenido en 0,08 s.

## Lecciones del video GTM hackü (oct-2026, 7 rondas de gauntlet)
- **Línea 2 diferida visible antes de animarse:** con `fromTo(... {immediateRender:false}, t+0.25)` la línea queda en su posición natural entre `t` y `t+0.25`. Haz `tl.set(".in",{yPercent:108}, t-0.01)` antes. Fue la causa de "titulares que se cruzan" en 5 costuras.
- **Primer mensaje que parpadea:** todo elemento animado con `fromTo` desde opacidad 0 debe estar oculto en el estado inicial; si no, se ve en frame 0, desaparece y vuelve a entrar. Si debe verse en el frame 0, no lo animes.
- **El fondo no va dentro de la cámara:** con zoom/translate de `#cam` el borde de la capa de fondo aparece como "costura". Fondo fuera de `#cam`; titulares y tarjetas de dato en una capa `#ui` fuera de la cámara.
- **Una sola autoridad por ventana:** un resorte de entrada largo se sigue aplicando después de que empieza la salida y deja el elemento pegado. Las entradas deben terminar antes de la salida (o usar duraciones fijas cortas).
- **Escenas que entran vacías:** el crítico lo nota siempre. Los 2 primeros mensajes de cada chat se ponen opacos en el primer frame de la escena (`tl.set`), el resto en el beat.
- **Audio — `loudnorm` se come la cola:** añadir `apad=pad_dur=1.5` antes de loudnorm y `atrim=0:DUR` después; y `apad` en la voz antes del `sidechaincompress` (si la voz termina, la música comprimida se corta).
- **Falsos positivos de las strips:** los frames van lado a lado y el borde entre dos frames parece un solape (logos "encimados"). Avisarlo en el prompt del crítico y verificar con frames sueltos.

## Lecciones de los gates por frame (oct-2026, frame_gates.py sobre el GTM ya aprobado)
- **El snapshot puede salir bien y el MP4 mal.** El render recorre los frames en orden; `snapshot --at` salta directo. En el GTM 4:5 (t ≈ 22,2 s) la tarjeta "Infografía" salta hacia arriba en el MP4 y vuelve despacio, pero en el seek directo está en su lugar. Además, a t = 8,2 s el teléfono queda ~2 px corrido según el orden de seek. 7 rondas de gauntlet visual no lo vieron; `parity` y `determinism` sí. Corre los dos gates en todas las transiciones antes de entregar.
- **`Motion.springEase` aterriza en 1 exacto** (antes dejaba un residuo de ~0,2 %: 0,08 px en 40 px). Los proyectos con una copia vieja de motion.js tienen ese residuo.
- **`gsap.set(el, obj)` muta `obj`** (le agrega duration, ease, etc.). Pasa una copia (`{...init}`) si vas a reutilizar el objeto.

## Lecciones del "Agente de ecommerce" (oct-2026, grabación real dentro de un teléfono)
- **`parity` con capas `<video>` da falsos ✗:** el snapshot escala el `<video>` con el filtrado del navegador (más blando); el render inyecta frames decodificados (nítidos). En la pantalla del teléfono, SSIM ~0,76–0,84; fuera de ella, ≥0,96, con +0 siempre mejor que ±1. No es el proxy: `--no-proxy` da los mismos números. Diagnóstico: SSIM por región (fuera del video ≥ 0,96 y +0 mejor que ±1 = OK) y documentarlo en VERIFY.md.
- **`frame_gates.py parity` con tiempos que no caen en un frame (9,05 s a 30 fps) lanza KeyError:** pasa tiempos múltiplos de 1/fps.
- **Grabación de pantalla fuente (Mac/iPhone Mirroring 420×872 a 75 fps):** recórtala dentro del borde redondeado (el escritorio asoma en las esquinas), recodifícala a 30 fps all-intra, ×2 con lanczos + unsharp suave, y enmárcala en el `.phone` de la marca con radio ≥ el de la grabación. Elimina las cargas en blanco del navegador cortando por tramos (c1…c5) con `data-media-start`.
- **Zoom de cámara sobre un teléfono bajo el titular:** con origen en el centro, el teléfono crece hacia arriba y tapa el titular. Pon el origen abajo (`540px 1900px`) y una escala ≤ 1,08, o el titular en `z-index` superior.

## Lecciones de la campaña hackü Day sept-2026 (5 videos, oct-2026)
- **Versión fijada:** `hyperframes@0.10.79` (probada el 27-dic-2026: `motion-studio-lab/02-hyperframes-upgrade/INFORME.md`). Usa `npx --yes hyperframes@0.10.79` y `export HF_PKG=hyperframes@0.10.79` (`frame_gates.py` la usa por defecto). Nunca `latest`: 0.8.143 salió rota y 0.10.64–65 dejaban un frame negro en los cortes. Antes de cambiar de versión: lint + render + `frame_gates` en un proyecto viejo. Desde 0.10.x los videos de adentro respetan el `start_time` del archivo: normaliza los clips a 0 antes de cada render con `bash ~/.claude/skills/motion-studio/scripts/normalize_clips.sh <proyecto>` (copia sin recomprimir, `-c copy -avoid_negative_ts make_zero`: mismos píxeles; probado el 27-dic: desfase −2 → 0 frames y paridad 11/11 ≥ 0,989) o salen 1–2 frames antes. El script reemplaza los archivos de `assets/` en su lugar: úsalo en el proyecto, nunca sobre originales compartidos. Si el proyecto no declara `data-fps`, renderiza con `--fps 60` o sale a 30. Proyectos cerrados con 0.8.140 se re-renderizan con 0.8.140.
- **Stacking context:** un `transform` en `#ui` crea su propio contexto; las capas que deben tapar la UI (iris, barridos) van DENTRO de `#ui`, no como hermanas con z-index.
- **Un solo driver `onUpdate` por elemento:** un reloj/contador movido por dos `onUpdate` se pisa al buscar. Escribe `textContent` como función de t desde un único driver.
- **Respiración de cámara contra quietas:** `#cam` scale 1→1,03 yoyo cada 2 compases elimina los tramos congelados que mide `report.txt` sin que se note como movimiento.
- **Probar un tramo:** `tl.tweenFromTo(OFF, OFF+DUR)`; `master.add(child, -OFF)` no funciona.
- **Determinismo:** dos tweens sobre la misma propiedad (y/scale) fallan en orden inverso → `fromTo` explícitos encadenados, una autoridad por ventana.
- **`<video>`:** dentro de un div con `left/top` explícitos (márgenes en % se descuadran en el render); póster = ÚLTIMO frame si el panel vive más que el clip. `parity` sobre capas de video da SSIM 0,87–0,91 y empates ±0,0002: falso positivo, medir por región.
- **Palabras ancla repetidas:** al atar un plano a una palabra de words.json, decide si es la primera o la ÚLTIMA aparición ("El" del cierre salía en "el tema").
- **Música ElevenLabs:** puede terminar antes o en seco → empalma compases sobre la grilla y re-empalma la cola; los huecos de solo música bajan 2–3 LU → trapecios de ganancia solo en esas ventanas.
- **Pronunciación de marca (voz fija hackü):** generar "hackü" sin contexto (previous/next_text lo arruina), probar grafías y semillas (Hákiu funcionó mejor que Jákiu en frase), cribar con Whisper medium y empalmar la palabra buena en la línea. Script: `hacku-day-2026-09/tools/hacku_fix.py`. Escucha humana final obligatoria.
- **Rondas reales hasta aprobar** (crítico nuevo por ronda): V1 7, MCP 4, Studio 7, Ecommerce 4, General 4. Presupuesta 4–7 rondas por pieza de ~40–80 s; el primer crítico rara vez pasa de 7.

## Versiones en otros idiomas (hackü Day PT/EN, oct-2026)
- **Misma línea de tiempo, otra voz:** cada línea traducida arranca donde arranca la original (atempo ≤ 1,15 si no cabe) → música, cortes y SFX no se tocan. Las anclas se mapean palabra a palabra (archivo de palabras con el texto original y los tiempos de su equivalente) y los build no cambian. Infra reutilizable: `hacku-day-2026-09/tools/i18n_vo.py`, `i18n_build.py`, `i18n_sfx.py`.
- **Lo que se rompe al traducir:** tiempos fijos en el film (beat N, zooms a hora fija) que ya no coinciden con la palabra; orden de palabras distinto ("fifteen-page PDF") que invierte secuencias; dos tweens sobre la misma propiedad cuando una ancla llega tarde (falla determinismo); salidas `y:+1300` sin ocultar que quedan asomando si el elemento traducido es más alto; textos más largos (usar `text-wrap:balance` + CSS por idioma).
- **Limpiar cada toma de TTS:** recortar 0,12 s después de la última palabra alineada + fundido de 60 ms. ElevenLabs deja respiraciones o arranques de sílaba al final que en la mezcla suenan a corte seco (el usuario lo oye; el crítico visual no).
- **Clips de grabación real:** revisarlos cuadro a cuadro (desplazamiento vertical entre frames); WhatsApp duplica burbujas y salta mientras llega una respuesta. Si falla, último frame limpio + empuje.
- **Música empalmada:** una pausa rítmica de la pista justo después de un silencio de diseño suena a "doble corte"; rellenarla con el mismo pasaje un tiempo antes.
- **Crítico nativo por video y por idioma** (subagente nuevo) antes de entregar: caza traducciones que suenan a traducción, texto propio que quedó en el idioma original y elementos encimados.

## Lecciones de «Pregúntale a Gira» (nov-2026, chat de WhatsApp con cámara 1,35–1,55×, 5 críticos)
- **`will-change: transform` bajo una cámara que escala rompe el determinismo:** Chrome reutiliza la rasterización de la capa a la escala anterior. Quitarlo de `#cam`, del teléfono y del hilo.
- **Indicadores «escribiendo…» invisibles pero en el flujo** cambian las posiciones según cuándo se midan: `display:none` hasta su ventana (`tl.set display:flex` en tIn) y geometría del hilo fija (medida una vez con Playwright tras `document.fonts.ready`).
- **`fromTo` desde un estado visible** (`{opacity:1, scaleY:.12}`) aplica el from al construir: la jirafa aplastada se veía desde el frame 0 como «manchas» sobre el texto. Bisección rápida: `display:none` por elemento en `snapshot --zoom`.
- **Salidas que dejan la capa 100 % fuera de cuadro** (y +1700) rasterizan distinto al volver por seek inverso: salir con `y` parcial + `opacity 0`.
- **`yoyo`/`stagger` en `to`** pueden depender del camino: pulsos como dos `fromTo` explícitos (helper `pulse`).
- **Residuo conocido:** con la cámara escalando el chat, el seek inverso aún da 29–33 dB PSNR en burbujas aunque el DOM sea idéntico (sonda de estilos); la paridad del MP4 pasa. Documentarlo en VERIFY.
- **Instalar con brew (zbar) puede actualizar x265 y romper ffmpeg** (`libx265.215.dylib`): `brew upgrade ffmpeg`.
- **Música de ElevenLabs que se apaga en la sección «Resolve»:** empalmar un tramo brillante en un downbeat y subir la música +7–10 dB cuando termina la voz (medir `ebur128` S por segundo ≥ −16).

## Lecciones del laboratorio (27-dic-2026)
- **UI con `matrix3d` sobre metraje:** `transform-origin: 0 0` y el elemento del tamaño de la captura; la homografía va del rectángulo de la UI a las esquinas (tl, tr, br, bl). Elige el frame con `floor(t·fps + 1e-4)`. Empuja los bordes 2–3 px hacia afuera o queda una línea verde del borde blando. `parity` da 0,95–0,96 a tamaño completo por las capas de video, con el frame correcto muy por encima de ±1; a ¼ da 0,992.
- **Física 3D:** se simula una vez fuera del video y se hornea una pose por paso (`templates/three-physics/`); nunca simular durante el seek. No uses `convexHull` de Rapier en piezas delgadas con bisel (dio mal la masa y se hundía): unión de `roundCuboid` + `roundCylinder` igual a la malla, con masa e inercia fijadas a mano.
- **Sombra 3D:** `VSMShadowMap` con `shadow.radius = 2 + altura × 1,6`; con `PCFSoftShadowMap` el objeto en el aire deja una placa dura.
- **WebGL:** todo lo caro (PMREM, texturas, `compileAsync`) se crea una vez; `render(t)` solo mueve transformaciones. HTML pegado al objeto: proyecta un punto local a píxeles en cada frame. 0.10.79 avisa que con WebGL captura por screenshot: es normal.
