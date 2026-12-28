# Ficha · x-elvar-glass-octopus

- **Fuente:** https://x.com/elvar_official/status/2118697979607437530 (pulpo robot con cabeza de vidrio, Three.js, 6-nov-2026, 261 k vistas)
- **Duración / formato:** 25.0 s · 1920x1080 @ 60 fps · música ~100 BPM, sin voz
- **Cortes detectados:** 0 (una toma de la app web)
- **Ingerido:** frames/, contact.jpg, beats.json (+ recorte de 7 s revisado aparte)
- **Método declarado:** "una skill gratis de Claude convierte una imagen en una máquina 3D que se desarma; le di un render de ChatGPT y una palabra, 'octopus'; Claude usó el render solo como objetivo…" (texto cortado).

## En una línea
**El mismo video que x-fokki-octopus-explode** (mismos estados, misma órbita de cámara, casi a los mismos segundos) con otra piel: verde menta en vez de naranja, cabeza de vidrio con un núcleo de mangueras corrugadas y luces verdes adentro, y los estados como pestañas arriba (Optics, Glass head, Arm, Core, Arm roots, Teardown, Release) que el cursor va tocando, con rótulos con línea guía sobre las piezas.

## Gramática
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo / estructura | Igual al pulpo naranja: nado de lado 0–3 s, armado de frente, cabeza que se abre ~6–8 s, un brazo separado ~9–11 s, vista inferior del pico ~13–14 s, teardown ~15–19 s, salida nadando 22–25 s. Prueba de que es la misma plantilla de skill con otro prompt. |
| Vidrio | La cúpula es una cáscara transparente con borde de Fresnel blanco y un reflejo suave; casi sin refracción ni cáusticas (lo de dentro no se deforma). Se cree "vidrio" por el contraste con el núcleo oscuro y las luces emisivas verdes. |
| Interfaz | Pestañas tipo píldora arriba (la activa en verde), rótulos con punto y línea guía anclados a las piezas, título centrado "Robotic Glass Octopus, Taken Apart". Paneles de datos a los lados (HUD). |

## Técnicas reutilizables → TECHNIQUES.md
- Refuerza "Despiece por estados con nombre" (variante: los estados son pestañas que se tocan, y rótulos anclados a las piezas).

## Nota 3D: three-physics vs Blender (la categoría "producto de vidrio")
- **Three.js llega a esto:** `MeshPhysicalMaterial` con `transmission ~1`, `thickness` bajo, `roughness 0.05`, `ior 1.45` y un mapa de entorno (HDRI de estudio) da la cáscara con Fresnel y reflejo. Lo creíble lo pone el contenido oscuro y emisivo detrás.
- **Necesita Blender:** refracción real que deforma lo de atrás, cáusticas, vidrio grueso, líquido. La regla de `three-physics.md` se mantiene: si el plano VENDE el vidrio, es Blender; si el vidrio es solo una tapa sobre otra cosa, Three.js alcanza.

## Lo que la hace de alto nivel
- Navegación por capítulos legible (pestañas + rótulos anclados): convierte el despiece en tutorial.
- Aviso: con 3 videos casi iguales en 1 semana, esto ya es plantilla; copiar la gramática, no el formato.
