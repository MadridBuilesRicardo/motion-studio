/* motion.js — movimiento "caro" y determinista para HyperFrames/GSAP o seek(t) puro.
   Todo es función pura del tiempo: se puede renderizar el frame 812 sin simular los anteriores. */
(function (root) {
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  // Resorte amortiguado en forma cerrada, 0 → 1. k = rigidez, d = amortiguación (masa 1).
  function spring(t, k = 170, d = 26) {
    if (t <= 0) return 0;
    const w0 = Math.sqrt(k), z = d / (2 * w0);
    if (z < 1) { const wd = w0 * Math.sqrt(1 - z * z);
      return 1 - Math.exp(-z * w0 * t) * (Math.cos(wd * t) + (z * w0 / wd) * Math.sin(wd * t)); }
    return 1 - Math.exp(-w0 * t) * (1 + w0 * t); // crítico
  }
  // Tiempo que tarda el resorte en asentarse (|1 - v| < eps). Útil como duración del tween.
  function settle(k = 170, d = 26, eps = 0.002) { let t = 0; while (t < 5) { t += 1 / 240; if (Math.abs(1 - spring(t, k, d)) < eps && Math.abs(1 - spring(t + 0.05, k, d)) < eps) return t; } return 5; }
  // Ease de GSAP a partir de un resorte: gsap.to(el, { x: 300, duration: settle(k,d), ease: springEase(k,d) })
  // p = 1 devuelve 1 exacto: sin esto queda un residuo (≈0,2 %) en el valor final del tween.
  function springEase(k = 170, d = 26) { const T = settle(k, d); return (p) => (p >= 1 ? 1 : spring(p * T, k, d)); }
  // Valor con varios objetivos: suma de un resorte por cambio (no se reinicia, queda continuo).
  function track(t, keys, k = 170, d = 26) { let v = keys[0][1];
    for (let i = 1; i < keys.length; i++) v += (keys[i][1] - keys[i - 1][1]) * spring(t - keys[i][0], k, d); return v; }
  // Indicador que se estira: borde delantero más rígido que el trasero.
  function indicator(t, stops, width = 120) { const lead = track(t, stops, 320, 30), trail = track(t, stops, 140, 22);
    return { left: Math.min(lead, trail), right: Math.max(lead, trail) + width }; }
  // Texto dentro de una caja que se transforma: entra después de iniciar el morph, sale antes del siguiente.
  function swapAlpha(t, tIn, tOut) { return Math.min(clamp((t - tIn - 0.08) / 0.12), clamp((tOut - 0.1 - t) / 0.1)); }
  // PRNG con semilla (nunca Math.random en render).
  function rng(seed) { return () => { seed |= 0; seed = (seed + 0x6D2B79F5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
  const PRESETS = { snappy: [320, 30], default: [170, 26], heavy: [120, 24], playful: [200, 14] }; // UI · contenedores/cámara · tipografía grande/logos · mascotas

  // ── Plan de movimiento (references/motion-spec.md): keyframes por propiedad {prop: [{t, v, ease}]},
  //    t relativo al inicio de la capa; el ease de un keyframe gobierna el tramo que LLEGA a él.
  // Ease: nombre GSAP ("power3.out"), "spring:<preset>" o {spring: [k, d]}.
  function toEase(e) {
    if (!e || e === "linear") return "none";
    if (typeof e === "string" && e.startsWith("spring:")) return springEase(...PRESETS[e.slice(7)]);
    if (e.spring) return springEase(...e.spring);
    return e;
  }
  // Retraso de cada elemento de un grupo; "random" usa semilla → mismo orden en cada render.
  function stagger(n, { interval = 0.06, order = "forward", seed = 1 } = {}) {
    const idx = [...Array(n).keys()];
    if (order === "reverse") idx.reverse();
    else if (order === "center") idx.sort((a, b) => Math.abs(a - (n - 1) / 2) - Math.abs(b - (n - 1) / 2) || a - b);
    else if (order === "random") { const r = rng(seed); for (let i = n - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [idx[i], idx[j]] = [idx[j], idx[i]]; } }
    const off = new Array(n); idx.forEach((el, rank) => { off[el] = +(rank * interval).toFixed(4); }); return off;
  }
  // Presets que GENERAN keyframes normales (editables, auditables); no son cajas negras.
  // dir = hacia dónde se mueve el elemento. dist en px. Salidas más cortas que entradas.
  function preset(name, { dir = "up", dist = 40, delay = 0, dur, ease = "spring:default", from = 0.9 } = {}) {
    const ax = dir === "left" || dir === "right" ? "x" : "y", sg = dir === "up" || dir === "left" ? -1 : 1;
    const isIn = name.endsWith("In"), d = dur ?? (isIn ? 0.5 : 0.3), t0 = delay, t1 = +(delay + d).toFixed(4);
    const isSpring = typeof ease === "object" || String(ease).startsWith("spring:");
    const e = isIn ? ease : isSpring ? "power2.in" : ease; // un resorte no sirve para salir: acelera
    const seg = (a, b) => [{ t: t0, v: a }, { t: t1, v: b, ease: e }];
    const pair = (a, b) => (isIn ? seg(a, b) : seg(b, a));
    const kind = name.replace(/In$|Out$/, "");
    if (kind === "fade") return { opacity: pair(0, 1) };
    if (kind === "slide") return { opacity: pair(0, 1), [ax]: pair((isIn ? -sg : sg) * dist, 0) }; // entra desde atrás, sale hacia dir
    if (kind === "scale") return { opacity: pair(0, 1), scale: pair(from, 1) };
    throw new Error(`preset desconocido: ${name} (fadeIn/Out, slideIn/Out, scaleIn/Out)`);
  }
  // Une keyframes de varios presets (p. ej. entrada + salida) por propiedad, ordenados por t.
  // Para REEMPLAZAR un preset, regenera la lista; no apiles dos entradas sobre la misma propiedad.
  function mergeKeys(...sets) { const out = {};
    for (const set of sets) for (const [p, ks] of Object.entries(set)) out[p] = [...(out[p] || []), ...ks];
    for (const p in out) out[p].sort((a, b) => a.t - b.t); return out; }
  // Keyframes → tweens GSAP sin solapes (una sola autoridad por propiedad y ventana).
  // Devuelve el estado inicial: aplícalo con gsap.set FUERA de la timeline (lo exige el lint).
  // fps alinea cada tiempo a un frame exacto (lección: finales de tween en múltiplos de 1/fps).
  function applyKeys(tl, target, keys, start = 0, { fps = 30 } = {}) {
    const q = (t) => Math.round((start + t) * fps) / fps, initial = {};
    for (const [prop, ks] of Object.entries(keys)) {
      const s = [...ks].sort((a, b) => a.t - b.t); initial[prop] = s[0].v;
      for (let i = 1; i < s.length; i++) {
        const a = s[i - 1], b = s[i], at = q(a.t), dur = q(b.t) - at;
        if (dur <= 0) continue;
        tl.fromTo(target, { [prop]: a.v }, { [prop]: b.v, duration: dur, ease: toEase(b.ease), immediateRender: false }, at);
      }
    }
    return initial;
  }
  root.Motion = { clamp, spring, settle, springEase, track, indicator, swapAlpha, rng, PRESETS,
    toEase, stagger, preset, mergeKeys, applyKeys };
})(typeof window !== "undefined" ? window : globalThis);
