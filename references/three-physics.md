# Receta · Objeto 3D de producto con física (HyperFrames + Three.js + Rapier)

Un teléfono cae a la mesa, rebota en el canto, se asienta con la pantalla arriba y una etiqueta HTML queda pegada a un punto del teléfono. Luz de estudio, sombra suave y la UI real como textura. 5 s, 1080×1920, 30 fps.

Plantilla: `~/.claude/skills/motion-studio/templates/three-physics/`. Cópiala a la carpeta del proyecto y corre `npm ci`. Evidencia de la prueba: `~/Desktop/projects/Cloudflare/motion-studio-lab/04-3d-fisica/`.

## Idea central

1. **La física se simula una sola vez, fuera del video.** `bake/bake.mjs` corre Rapier con paso fijo de 1/60 s y guarda una pose por paso en `assets/poses-<toma>.json` (`[x,y,z,qx,qy,qz,qw]`, redondeado a 5 decimales).
2. **La escena solo lee `pose(t)`.** `assets/scene.js` interpola entre dos poses (lineal + slerp) y dibuja. Nunca simula, no usa reloj ni `requestAnimationFrame`. Un seek a cualquier t da siempre el mismo frame.
3. **La misma geometría sirve para la física y para el dibujo** (`assets/object.mjs`). Así el canto toca la mesa donde se ve que toca.

## Pasos

```bash
cp -R ~/.claude/skills/motion-studio/templates/three-physics <proyecto> && cd <proyecto>
npm ci                       # versiones fijas: rapier3d-compat 0.21.0, three 0.187.0, esbuild 0.25.12
npm run vendor               # solo si cambias la versión de three
npm run shot -- <drop|pile|flip>    # elige la toma (escribe assets/shot.js), la hornea y revisa el contacto
npm run bake:check -- <toma>        # hornea 2 veces y compara byte a byte
npx -y hyperframes@0.10.79 lint .
python3 ~/.claude/skills/motion-studio/scripts/heavy.py -- npx -y hyperframes@0.10.79 render . -o renders/out.mp4 --workers 1
```

Tomas incluidas (28-dic): **drop** (el celular cae y se voltea), **pile** (dos fichas de marca caen y el celular queda encima de las dos) y **flip** (una bola golpea una píldora, que se voltea de «Pendiente» a «Aprobado»). Cada toma: `bake/shots.mjs` (cuerpos en orden fijo: forma, masa, pose inicial, velocidades, fricción, cara esperada `expectUp`, vueltas `flips`), `assets/shots/<toma>.js` (escena, textos, capa HTML) y `assets/poses-<toma>.json` (una pista por cuerpo). `assets/stage.js` reúne luz, mesa, sombras y lectura de poses. Formas: `phone`, `tile`, `pill`, `ball`. `node bake/bake.mjs --shot flip --tune` busca el golpe que voltea. Evidencia de pile y flip: `motion-studio-lab/07-3d-extra/RECETA.md`.

Para ajustar la toma drop: edita `SHOT` en `bake/bake.mjs` (altura, giro, rebote, fricción) y `FILM` en `assets/scene.js` (`dropAt`, `slowmo`). `npm run bake -- --tune` prueba una grilla de giros y muestra cuál cae con la pantalla arriba. Cambia la captura en `assets/ui/screen.jpg` (relación de aspecto libre: se recorta tipo "cover").

## Revisión de contacto (en el horneado)

Con varios cuerpos se mide con dos fuentes (la malla y la `contactDist` de Rapier), también entre cuerpos y en cada subpaso. Falla si algo penetra más de 0,2 mm, si un cuerpo en reposo queda a más de 0,2 mm de todo apoyo, si no llega al reposo, si la cara final no es la esperada o si `flips` no es exacto.

Por cada paso se mide el punto más bajo de la malla real contra la mesa (y = 0). El horneado falla si:
- penetra más de 0,2 mm,
- queda flotando en reposo (más de 0,2 mm),
- no termina con la pantalla arriba (`finalScreenUp` < 0,99).

Resultado actual: primer contacto 0,217 s de simulación (0,59 s del video), un micro-rebote (sale 0,350 s y vuelve 0,367 s), reposo 0,583 s (1,26 s del video). Penetración máxima 0,05 mm. En reposo, entre −0,016 y −0,003 mm. Pantalla arriba = 1,0.

## Reglas que aprendimos

- **Cuerpo contra cuerpo:** con los valores por defecto de Rapier un cuerpo se hunde en otro (el celular atravesaba la ficha 1,3 cm). Usa 8 subpasos fijos por pose guardada, 1 cm de distancia de predicción y 8 iteraciones del solver: todos los pares quedan bajo 0,1 mm. (La toma drop conserva los valores por defecto para no cambiar sus poses.)
- **Para voltear una píldora:** borde inferior redondo (bisel ~0,9 cm en 2 cm de alto), una bola más chica que ese bisel y efecto de retroceso (−800 rad/s). Empujarla solo la arrastra. Es caótico: la revisión exige exactamente 1 paso de canto.
- **El contenido depende de la pose, nunca del reloj:** la cara y el chip HTML cambian cuando `up·y` de la píldora cambia de signo, leído del cuaternión horneado.
- **El primer toque se mide por subpaso:** una bola a 300 cm/s avanza 5 cm entre dos poses guardadas.

- **No uses `convexHull` de Rapier para piezas delgadas con bisel.** Con 840 puntos casi coplanares dio mal la masa y el teléfono se hundía. Usa una unión de `roundCuboid` + `roundCylinder` (igual a la malla) y fija masa e inercia a mano. Si no, los colliders superpuestos cuentan la masa dos veces.
- **Paso fijo y nada de aleatorio** en el horneado. CCD activo para que no atraviese la mesa en la caída.
- **Cámara de cine lenta (`slowmo` 0,55)** sobre la física real: el ojo lee el golpe y el giro. La cámara se encuadra sola sobre la pose final; un horneado nuevo reencuadra solo.
- **Sombra:** `VSMShadowMap` con `shadow.radius = 2 + altura × 1,6`. La penumbra crece cuando el objeto sube, como con un softbox. Con `PCFSoftShadowMap` la sombra del teléfono en el aire salía como una placa dura. Además va una sombra de contacto (mancha radial) que se oscurece al tocar la mesa.
- **Todo lo caro se crea una vez:** PMREM del entorno, texturas, `compileAsync`. `render(t)` solo mueve transformaciones.
- **HTML pegado al objeto:** `scene.anchors(t)` proyecta un punto local del teléfono a píxeles en cada frame y la etiqueta y su línea se colocan desde ahí. El ancho de la etiqueta se mide una vez, después de cargar las fuentes y antes de cualquier transformación.
- **Timeline síncrona.** La escena 3D se engancha en `window.__hf.buildReady.main`; el runtime espera esa promesa antes de capturar.
- HyperFrames 0.10.79 avisa que con WebGL usa la captura por screenshot (más lenta). Es normal.

## Pruebas (27-dic-2026)

| Qué | Resultado |
|---|---|
| Horneado dos veces | byte a byte iguales, sha256 `30176dab…5573220` (las 2 corridas y `poses.json`) |
| `frame_gates.py determinism` (9 instantes: 0,5 · 0,6 · 0,7 · 0,8 · 0,9 · 1,3 · 2,3 · 2,6 · 4,8 s) | PASA: SSIM 1,00000 en orden inverso y en segunda corrida (PSNR inf; 90,4 dB a 4,8 s) |
| `frame_gates.py parity` a resolución completa, mismos 9 instantes | PASA: SSIM del frame correcto entre 0,9821 y 0,9943, siempre por encima de los vecinos ±1. A 1,3 s empata (0,9907): el teléfono ya está quieto |
| Memoria del render (heavy.py, `--workers 1`) | pico 1,1 GB |
| Frames mirados | contacto 0,6 s, rebote 0,8–0,9 s, reposo 1,3 s, etiqueta 2,3–4,8 s: sin hundirse en la mesa, sin flotar, sombra presente |

Render: `motion-studio-lab/04-3d-fisica/renders/three-physics-v4.mp4`. Frames: `shots/v7-mp4-final/`, `gates/` de esa carpeta.

## Límites

- El material es "producto limpio", no foto real: no hay reflejos trazados, cáusticas ni desenfoque de lente físico.
- Varios cuerpos y píldora que se voltea: probados el 28-dic (tomas pile y flip). La píldora no voltea en su sitio (salta y avanza ~13 cm), el golpe se ve a medias porque la bola queda detrás del borde y no hay sombra de contacto entre cuerpos.
- La captura de la pantalla es un JPG fijo. Una pantalla que cambia necesitaría una secuencia de imágenes o un `CanvasTexture` que dependa solo de t.
- La captura real dice "hackU" porque así se veía el chat: no se redibuja.

## ¿Cuándo hace falta Blender?

| Necesitas | Three.js en HyperFrames | Blender (Cycles) |
|---|---|---|
| Producto que cae, rebota, gira, UI en pantalla, etiquetas que lo siguen | Sí: determinista, rápido, se edita con código | Excesivo |
| Vidrio, metal pulido o piel con reflejos y refracciones reales | Aproximado (entorno + clearcoat) | Sí |
| Tela, líquidos, humo, partículas que chocan entre sí | No (Rapier solo hace cuerpos rígidos) | Sí (cloth, Mantaflow) |
| Desenfoque de lente, motion blur y luz rebotada reales | Falso o caro | Sí |
| Cambiar el texto o la UI y volver a renderizar en minutos | Sí | Lento (render por frame en segundos o minutos) |

Regla: si el plano vende la **interfaz** o el **gesto**, Three.js. Si vende el **material** (un frasco, una tela, un líquido), Blender, y el MP4 o la secuencia PNG entran a HyperFrames como `<video>`.
