// Tests de motion.js. Uso: node motion.test.cjs  (desde una carpeta con gsap instalado: npm i gsap)
const assert = require("assert"); const { gsap } = require(require.resolve("gsap", { paths: [process.cwd(), __dirname] }));
require(__dirname + "/motion.js"); const M = globalThis.Motion;
// stagger
assert.deepStrictEqual(M.stagger(4, { interval: 0.1 }), [0, 0.1, 0.2, 0.3]);
assert.deepStrictEqual(M.stagger(4, { interval: 0.1, order: "reverse" }), [0.3, 0.2, 0.1, 0]);
assert.deepStrictEqual(M.stagger(5, { interval: 1, order: "center" }), [3, 1, 0, 2, 4]);
const r1 = M.stagger(8, { order: "random", seed: 7 }), r2 = M.stagger(8, { order: "random", seed: 7 }), r3 = M.stagger(8, { order: "random", seed: 8 });
assert.deepStrictEqual(r1, r2); assert.notDeepStrictEqual(r1, r3);
assert.deepStrictEqual([...r1].sort((a,b)=>a-b), M.stagger(8)); // permutación de los mismos retrasos
// preset
const inK = M.preset("slideIn", { dir: "up", dist: 40, delay: 0.2 });
assert.deepStrictEqual(inK.y, [{ t: 0.2, v: 40 }, { t: 0.7, v: 0, ease: "spring:default" }]);
const outK = M.preset("slideOut", { dir: "left", delay: 2 });
assert.deepStrictEqual(outK.x, [{ t: 2, v: 0 }, { t: 2.3, v: -40, ease: "power2.in" }]);
assert.throws(() => M.preset("spin"));
const keys = M.mergeKeys(inK, outK);
assert.strictEqual(keys.opacity.length, 4);
// applyKeys con GSAP real + determinismo por seek
function build() { const o = { y: 999, x: 999, opacity: 999 }; const tl = gsap.timeline({ paused: true });
  const init = M.applyKeys(tl, o, keys, 1.0, { fps: 30 }); gsap.set(o, { ...init }); return { o, tl, init }; }
const { o, tl, init } = build();
assert.deepStrictEqual(init, { opacity: 0, y: 40, x: 0 });
const sample = (tl, o, t) => (tl.seek(t), [o.opacity, o.y, o.x].map(v => +v.toFixed(5)).join(","));
const ts = [0, 1.1, 1.25, 1.7, 2.5, 3.1, 3.2, 3.4, 5];
const fwd = ts.map(t => sample(tl, o, t));
const B = build(); const rev = [...ts].reverse().map(t => sample(B.tl, B.o, t)).reverse();
assert.deepStrictEqual(fwd, rev); console.log("seek fwd==rev ✓", fwd.join(" | "));
assert.strictEqual(sample(tl, o, 0.5), "0,40,0");          // antes de empezar: estado inicial
assert.strictEqual(sample(tl, o, 2.5), "1,0,0");           // asentado
assert.strictEqual(sample(tl, o, 3.4), "0,0,-40");         // salió
// tiempos alineados a frames
tl.getChildren().forEach(c => { for (const v of [c.startTime(), c.endTime()]) assert.ok(Math.abs(v*30 - Math.round(v*30)) < 1e-6, v); });
// spring ease object
assert.strictEqual(typeof M.toEase({ spring: [320, 30] }), "function"); assert.strictEqual(M.toEase("linear"), "none");
console.log("todos los tests de motion.js pasan");
