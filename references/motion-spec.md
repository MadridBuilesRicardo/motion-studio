# Plan de movimiento · keyframes antes que GSAP

"Entra con fade" no es un plan. Antes de escribir GSAP, cada plano declara su física en datos: qué propiedad, de qué valor a cuál, en qué tiempo y con qué curva. Así el crítico puede auditar el movimiento contra el plan, y un cambio es editar un número, no reescribir tweens. (Idea tomada del modelo de datos del editor de motion de Nate Parrott.)

## Formato (`docs/motion-plan.json`, uno por proyecto)
```json
{
  "fps": 30,
  "shots": {
    "s2-chat": {
      "start": 4.0,
      "layers": {
        ".bubble":  { "preset": ["slideIn", {"dir": "up", "dist": 40, "ease": "spring:snappy"}],
                      "stagger": {"interval": 0.08, "order": "forward"} },
        "#title":   { "keys": { "opacity": [{"t": 0, "v": 0}, {"t": 0.4, "v": 1, "ease": "power3.out"}],
                                "y":       [{"t": 0, "v": 24}, {"t": 0.5, "v": 0, "ease": "spring:heavy"}] } },
        "#cam":     { "keys": { "scale": [{"t": 0, "v": 1}, {"t": 3.0, "v": 1.04, "ease": "linear"}] } }
      }
    }
  }
}
```
- `t` es relativo al `start` del plano. El `ease` de un keyframe gobierna el tramo que **llega** a él.
- Eases: nombre GSAP (`power3.out`), `"spring:<preset>"` (snappy · default · heavy · playful) o `{"spring": [k, d]}`.
- `preset`: `fadeIn/Out`, `slideIn/Out`, `scaleIn/Out` con `dir`, `dist`, `delay`, `dur`, `ease`. Genera keyframes normales; para cambiarlo se regenera, no se apila otro encima.
- `stagger`: `order` forward · reverse · center · random (con `seed`, mismo orden en cada render).

## De plan a timeline (assets/motion.js)
```js
const keys = Motion.mergeKeys(
  Motion.preset("slideIn", { dir: "up", ease: "spring:snappy" }),
  Motion.preset("fadeOut", { delay: 2.6 }));
const offs = Motion.stagger(bubbles.length, { interval: 0.08 });
bubbles.forEach((el, i) => {
  const init = Motion.applyKeys(tl, el, keys, SHOT_START + offs[i], { fps: 30 });
  gsap.set(el, { ...init }); // fuera de la timeline; copia: gsap.set muta su objeto
});
```
`applyKeys` encadena tweens sin solapes (una autoridad por propiedad), usa `immediateRender:false` y alinea los tiempos a frames exactos: así evita tres errores que ya están en `hyperframes-lessons.md`.

## Reglas del plan
- Cada entrada tiene su salida o su relevo declarado; las salidas son más cortas que las entradas y aceleran.
- No hay dos keyframes de la misma propiedad que se pisen en el mismo intervalo.
- Ninguna capa del plan depende de `Date.now`, `Math.random` sin semilla, animaciones CSS ni estado acumulado. Todo valor debe salir de `(plan, t)`.
- El crítico compara el render con el plan: si una tira muestra un movimiento que el plan no declara, es un bug.
