# Reglas del estudio de motion (copiar a la raíz de cada proyecto de video)

## Contrato de render
- Cada pieza es función pura del tiempo (HyperFrames: timelines GSAP pausados; motor propio: window.seek(t)).
- Nada de CSS transitions, setTimeout ni requestAnimationFrame en render; nada de Math.random (usar Motion.rng).
- Resortes de assets/motion.js para todo lo que deba sentirse con masa.

## Look
- Prohibido por defecto: título centrado sobre degradado, todo entrando con fade, etiquetas en esquinas, marcos, glow en UI, partículas genéricas, blobs difusos de fondo.
- Una fuente display y una de UI (o la de la marca). Un acento salvo que el brief diga otra cosa.
- Algo nuevo cada 2–4 s. Sin silencios ni pausas muertas salvo pedido explícito.

## Sonido
- Pista suministrada → medir con beats.py. Si no, componer (ElevenLabs Music) o sintetizar. Golpes en beats/downbeats medidos. −14 a −16 LUFS.

## Antes de mostrarme nada
1. Hojas de crítica (critique_sheets.sh) y mirarlas de verdad.
2. Puntuar con references/critique-rubric.md. Corregir los 3 peores. Repetir hasta 8+.
3. Solo entonces el render completo.

## Costuras entre beats (del student-kit)
- El comentario de cada tween de salida nombra el tween de entrada del beat vecino ("si no puedes nombrarlo, no diseñaste la costura").
- Velocidad igualada en el corte: salida `.in` corta, entrada `.out` ~3× más larga, misma dirección.
- Dos movimientos seguidos sobre el mismo sujeto se funden en un solo gesto (`power2.inOut` compartido).
- Cámara y wipe van en secuencia, nunca a la vez; la capa que tapa queda opaca antes de mover la cámara.
- Ningún rótulo a menos de 60 px del borde.
