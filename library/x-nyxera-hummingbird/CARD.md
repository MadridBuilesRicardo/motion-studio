# Ficha · x-nyxera-hummingbird

- **Fuente:** https://x.com/Nyxera0x/status/2116936449442357694 (colibrí mecánico Three.js, 1-nov-2026, 142 k vistas)
- **Duración / formato:** 20.3 s · 1920x1080 @ 60 fps · música ~100 BPM, sin voz
- **Cortes detectados:** 0 (una toma de la app web)
- **Ingerido:** frames/, contact.jpg, strips/my_a.jpg, beats.json
- **Método declarado:** "una skill gratis de Claude convirtió una imagen en el modelo; el pájaro es Three.js: 300…" (texto cortado). Misma plantilla de interfaz, paleta y tipografía que x-fokki-octopus-explode (consola crema/naranja con rótulo de estado): parece la misma skill o el mismo autor.

## En una línea
El mismo gesto de despiece que el pulpo, con otro objeto: el colibrí vuela con las alas convertidas en estela (blur de 48 aleteos/s), un estado "SLOW-MO" congela las alas y deja ver su estructura, y "TEARDOWN" lo deshace en piezas que flotan dentro de una esfera guía.

## Gramática
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | Estados cada ~1,5–3 s: BANKING 0–1.5, HOVER, WING OFF 1.8–2.2, SLOW-MO 2.2–3, OPTICS OPEN ~5, TAIL FANNED ~6.5, HUB OPEN ~10–12, TEARDOWN ~13–15.5, HOVER, CLIMB-OUT 18–20. |
| Cámara | Órbita y acercamientos fuertes a la cabeza (OPTICS OPEN, 5 s) y al encastre del ala (HUB OPEN, 11 s). |
| Easing / física | Alas a "48 Hz": se dibujan como abanico de copias semitransparentes grises (estela), no como un ala que se mueve; al pasar a WING OFF/SLOW-MO (1,8 s) en ~0,3 s quedan quietas y nítidas, con nervaduras naranjas. TEARDOWN: piezas que se separan radialmente desde el centro, con giro propio, dentro de un anillo/esfera de guía, en ~1 s, y se rearman. |
| Material | Blanco cerámico, negro, naranja; el ala es membrana translúcida con nervaduras (lo único "semi-transparente"). |

## Técnicas reutilizables → TECHNIQUES.md
1. Cámara lenta que revela la estructura (nueva).
2. Refuerza "Despiece por estados con nombre".

## Nota 3D: three-physics vs Blender
- **Three.js alcanza:** la estela del ala (N copias del ala rotadas a distintos ángulos con opacidad baja = motion blur falso, determinista), el despiece radial y la órbita. Material mate + membrana con `transparent` y `alphaMap`.
- **Blender:** plumas reales, subsurface en la membrana o motion blur real del aleteo.

## Lo que la hace de alto nivel
- El contraste velocidad ↔ quietud: primero el ala es solo un borrón, luego se ve cada nervadura.
- Igual que el pulpo: el HUD es 🚫 hackü; vale el objeto y la gramática de estados.
