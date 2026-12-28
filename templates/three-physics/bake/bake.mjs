// Bake a rigid-body simulation ONCE, offline, with a fixed 1/60 step.
// Output: assets/poses-<shot>.json — one pose track per body, one pose per physics step
// [x,y,z,qx,qy,qz,qw] rounded to 5 decimals. The composition only reads pose(t); it never
// simulates. Same input => same bytes.
//
//   node bake/bake.mjs --shot pile              -> assets/poses-pile.json + contact report
//   node bake/bake.mjs --shot pile --out f.json -> write elsewhere (determinism check)
//   node bake/bake.mjs --shot flip --tune       -> deterministic grid search (see TUNE)
import RAPIER from "@dimforge/rapier3d-compat";
import * as THREE from "three";
import { readFileSync, writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { SHAPES, colliderParts, massProps, meshPoints } from "../assets/object.mjs";
import { SHOTS } from "./shots.mjs";

const r5 = (v) => Math.round(v * 1e5) / 1e5; // fixed precision => stable bytes
const TABLE = "table";

function radiusOf(o) {
  return o.kind === "ball" ? o.radius : 0.5 * Math.hypot(o.width, o.length, o.thickness);
}

export async function simulate(shot) {
  await RAPIER.init();
  const world = new RAPIER.World({ x: 0, y: shot.gravity, z: 0 });
  // Optional fixed substeps: the world advances step/substeps per solver step and a pose is
  // recorded every `substeps` steps, so poses stay at the fixed 1/60 grid.
  const sub = shot.solver?.substeps ?? 1;
  world.timestep = shot.step / sub;
  // Optional solver settings (stiffer contacts for stacks and fast impacts). The drop shot
  // keeps Rapier's defaults so its bytes match the original template.
  const sv = shot.solver || {};
  if (sv.lengthUnit) world.lengthUnit = sv.lengthUnit;
  if (sv.allowedError) world.integrationParameters.normalizedAllowedLinearError = sv.allowedError;
  if (sv.iterations) world.numSolverIterations = sv.iterations;
  if (sv.pgs) world.integrationParameters.numInternalPgsIterations = sv.pgs;
  if (sv.contactHz) world.integrationParameters.contact_natural_frequency = sv.contactHz;
  if (sv.predict) world.integrationParameters.normalizedPredictionDistance = sv.predict;

  // Table: thick fixed slab whose top face is y = 0.
  const tableBody = world.createRigidBody(RAPIER.RigidBodyDesc.fixed().setTranslation(0, -5, 0));
  const tableCol = world.createCollider(
    RAPIER.ColliderDesc.cuboid(200, 5, 200).setFriction(shot.table.friction).setRestitution(shot.table.restitution),
    tableBody,
  );

  // Bodies, in the fixed order of shot.bodies.
  const B = shot.bodies.map((spec) => {
    const o = SHAPES[spec.shape];
    const q = new THREE.Quaternion().setFromEuler(new THREE.Euler(...spec.start.eulerXYZ, "XYZ"));
    const body = world.createRigidBody(
      RAPIER.RigidBodyDesc.dynamic()
        .setTranslation(...spec.start.pos)
        .setRotation({ x: q.x, y: q.y, z: q.z, w: q.w })
        .setLinvel(...spec.linvel)
        .setAngvel({ x: spec.angvel[0], y: spec.angvel[1], z: spec.angvel[2] })
        .setLinearDamping(spec.linearDamping)
        .setAngularDamping(spec.angularDamping)
        .setCcdEnabled(true),
    );
    const cols = colliderParts(o).map((part) => world.createCollider(
      RAPIER.ColliderDesc[part.type](...part.args)
        .setTranslation(...part.at)
        .setDensity(0)
        .setFriction(spec.friction)
        .setRestitution(spec.restitution),
      body,
    ));
    const mp = massProps(spec.mass, o);
    body.setAdditionalMassProperties(mp.mass, { x: 0, y: 0, z: 0 }, { x: mp.inertia[0], y: mp.inertia[1], z: mp.inertia[2] }, { x: 0, y: 0, z: 0, w: 1 }, true);
    return { spec, o, body, cols, pts: meshPoints(THREE, o), rad: radiusOf(o), frames: [], minY: [], lin: [], ang: [], upY: [] };
  });

  // Pair bookkeeping (i < j), plus body-vs-table.
  const pairs = [];
  for (let i = 0; i < B.length; i++) for (let j = i + 1; j < B.length; j++) pairs.push([i, j]);
  const pen = pairs.map(() => []);   // geometric: deepest mesh vertex of one body inside the other's colliders (cm, >= 0)
  const gap = pairs.map(() => []);   // geometric: closest mesh vertex of one body to the other's colliders (cm, 0 if touching/inside)
  const rap = pairs.map(() => []);   // Rapier manifolds: min contactDist (cm, negative = penetration; null = no manifold)
  const rapT = B.map(() => []);      // same, body vs table

  const v = new THREE.Vector3(), rq = new THREE.Quaternion(), up = new THREE.Vector3();
  const pt = { x: 0, y: 0, z: 0 };
  const worldPts = (b) => {
    const t = b.body.translation(), r = b.body.rotation();
    rq.set(r.x, r.y, r.z, r.w);
    const out = new Float64Array(b.pts.length);
    for (let i = 0; i < b.pts.length; i += 3) {
      v.set(b.pts[i], b.pts[i + 1], b.pts[i + 2]).applyQuaternion(rq);
      out[i] = v.x + t.x; out[i + 1] = v.y + t.y; out[i + 2] = v.z + t.z;
    }
    return out;
  };
  // vertices of `a` against colliders of `b`: [max inside depth, min outside distance]
  const vsColliders = (wp, b) => {
    let depth = 0, dist = Infinity;
    for (let i = 0; i < wp.length; i += 3) {
      pt.x = wp[i]; pt.y = wp[i + 1]; pt.z = wp[i + 2];
      for (const c of b.cols) {
        const p = c.projectPoint(pt, false);
        if (!p) continue;
        const d = Math.hypot(p.point.x - pt.x, p.point.y - pt.y, p.point.z - pt.z);
        if (p.isInside) { depth = Math.max(depth, d); dist = 0; } else dist = Math.min(dist, d);
      }
    }
    return [depth, dist];
  };
  const minDist = (ca, cb) => {
    let m = null;
    for (const c1 of ca) for (const c2 of cb) {
      world.contactPair(c1, c2, (man) => {
        for (let k = 0; k < man.numContacts(); k++) { const d = man.contactDist(k); if (m === null || d < m) m = d; }
      });
    }
    return m;
  };

  const record = () => {
    const W = B.map(worldPts);
    B.forEach((b, i) => {
      const t = b.body.translation(), r = b.body.rotation();
      b.frames.push([t.x, t.y, t.z, r.x, r.y, r.z, r.w].map(r5));
      let m = Infinity;
      for (let k = 1; k < W[i].length; k += 3) m = Math.min(m, W[i][k]);
      b.minY.push(m);
      const lv = b.body.linvel(), av = b.body.angvel();
      b.lin.push(Math.hypot(lv.x, lv.y, lv.z));
      b.ang.push(Math.hypot(av.x, av.y, av.z));
      up.set(0, 1, 0).applyQuaternion(rq.set(r.x, r.y, r.z, r.w));
      b.upY.push(up.y);
      rapT[i].push(minDist(b.cols, [tableCol]));
    });
    pairs.forEach(([i, j], k) => {
      const a = B[i], b = B[j];
      const ta = a.body.translation(), tb = b.body.translation();
      const far = Math.hypot(ta.x - tb.x, ta.y - tb.y, ta.z - tb.z) > a.rad + b.rad + 1;
      if (far) { pen[k].push(0); gap[k].push(Infinity); rap[k].push(null); return; }
      const [d1, g1] = vsColliders(W[i], b), [d2, g2] = vsColliders(W[j], a);
      pen[k].push(Math.max(d1, d2));
      gap[k].push(Math.min(g1, g2));
      rap[k].push(minDist(a.cols, b.cols));
    });
  };
  record();
  const n = Math.round(shot.duration / shot.step);
  // Contacts can start and end between two recorded poses (fast ball): also probe every substep.
  const subFirst = pairs.map(() => null), subMin = pairs.map(() => Infinity);
  for (let s = 0; s < n; s++) {
    for (let k = 0; k < sub; k++) {
      world.step();
      pairs.forEach(([i, j], q) => {
        const d = minDist(B[i].cols, B[j].cols);
        if (d === null) return;
        subMin[q] = Math.min(subMin[q], d);
        if (subFirst[q] === null && d < 0.03) subFirst[q] = (s * sub + k + 1) * shot.step / sub;
      });
    }
    record();
  }
  world.free();
  return { B, pairs, pen, gap, rap, rapT, subFirst, subMin };
}

// Contact report per body and per pair. Fails on: penetration > tol (table or other body,
// geometric or Rapier), floating at rest (no support within tol), wrong face up, wrong flip count.
export function report(sim, shot) {
  const { B, pairs, pen, gap, rap, rapT, subFirst, subMin } = sim;
  const touch = 0.03; // cm: within this of the table counts as touching
  const fails = [];
  const bodies = B.map((b, i) => {
    let phases = 0, inC = false, first = null;
    for (let s = 0; s < b.minY.length; s++) {
      const c = b.minY[s] < touch;
      if (c && !inC) { phases++; if (first === null) first = s * shot.step; }
      inC = c;
    }
    let settleIdx = 0;
    for (let s = b.lin.length - 1; s >= 0; s--) {
      if (b.lin[s] > shot.settleSpeed || b.ang[s] > shot.settleSpin) { settleIdx = s + 1; break; }
    }
    const rested = settleIdx < b.lin.length;
    // support gap at rest: table (mesh lowest point) or another body (mesh vs colliders)
    let restSupport = -Infinity;
    for (let s = settleIdx; s < b.lin.length; s++) {
      let g = Math.max(0, b.minY[s]);
      pairs.forEach(([p, q], k) => { if (p === i || q === i) g = Math.min(g, gap[k][s]); });
      restSupport = Math.max(restSupport, g);
    }
    let flips = 0;
    for (let s = 1; s < b.upY.length; s++) if (Math.sign(b.upY[s]) !== Math.sign(b.upY[s - 1]) && b.upY[s] !== 0) flips++;
    const rapMin = rapT[i].reduce((m, d) => (d === null ? m : Math.min(m, d)), Infinity);
    const last = b.frames.at(-1);
    const r = {
      name: b.spec.name,
      firstTableContact_s: first === null ? null : r5(first),
      tableContactPhases: phases,
      settle_s: rested ? r5(settleIdx * shot.step) : null,
      maxTablePenetration_mesh_cm: r5(Math.max(0, -Math.min(...b.minY))),
      maxTablePenetration_rapier_cm: rapMin === Infinity ? null : r5(Math.max(0, -rapMin)),
      restSupportGap_cm: rested ? r5(restSupport) : null,
      finalUpY: r5(b.upY.at(-1)),
      edgeOnCrossings: flips,
      finalPos_cm: [last[0], last[1], last[2]],
    };
    const s = b.spec, tol = shot.tol;
    if (r.maxTablePenetration_mesh_cm > tol || (r.maxTablePenetration_rapier_cm ?? 0) > tol) fails.push(`${s.name}: table penetration`);
    if (!rested) fails.push(`${s.name}: never comes to rest`);
    else if (r.restSupportGap_cm > tol) fails.push(`${s.name}: floating at rest (${r.restSupportGap_cm} cm)`);
    if (s.expectUp && r.finalUpY * s.expectUp < (s.minUp ?? 0.99)) fails.push(`${s.name}: wrong face up (upY ${r.finalUpY})`);
    if (s.flips !== undefined && flips !== s.flips) fails.push(`${s.name}: ${flips} edge-on crossings, expected ${s.flips}`);
    return r;
  });
  const pairRep = pairs.map(([i, j], k) => {
    const rp = rap[k].filter((d) => d !== null);
    let touchSteps = 0, firstTouch = null;
    gap[k].forEach((g, s) => { if (g < touch) { touchSteps++; if (firstTouch === null) firstTouch = s * shot.step; } });
    const r = {
      pair: `${B[i].spec.name}-${B[j].spec.name}`,
      firstTouch_s: firstTouch === null ? null : r5(firstTouch),
      touchSteps,
      maxPenetration_mesh_cm: r5(Math.max(...pen[k])),
      maxPenetration_rapier_cm: rp.length ? r5(Math.max(0, -Math.min(...rp))) : null,
      firstTouch_substep_s: subFirst[k] === null ? null : r5(subFirst[k]),
      maxPenetration_rapier_substeps_cm: subMin[k] === Infinity ? null : r5(Math.max(0, -subMin[k])),
    };
    if (r.maxPenetration_mesh_cm > shot.tol || (r.maxPenetration_rapier_cm ?? 0) > shot.tol) fails.push(`${r.pair}: body penetration`);
    return r;
  });
  return { bodies, pairs: pairRep, fails };
}

// Deterministic grid searches, per shot (only used with --tune).
const TUNE = {
  flip: function* (shot) {
    // ball in a low arc: vary backspin, forward speed and mass (16 runs, ~0.4 s each)
    for (const spin of [0, -800]) for (const vz of [260, 300]) for (const m of [0.5, 0.75]) for (const vy of [45, 60]) {
      const ball = { ...shot.bodies[1], mass: m, linvel: [0, vy, vz], angvel: [spin, 0, 0] };
      yield [`spin=${spin} vz=${vz} m=${m} vy=${vy}`, { ...shot, bodies: [shot.bodies[0], ball] }];
    }
  },
};

async function main() {
  const args = process.argv.slice(2);
  const arg = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
  // default shot = the one index.html renders (assets/shot.js)
  const current = readFileSync(new URL("../assets/shot.js", import.meta.url), "utf8").match(/SHOT = "(\w+)"/)[1];
  const name = arg("--shot", current);
  const shot = SHOTS[name];
  if (!shot) { console.error(`unknown shot "${name}" (have: ${Object.keys(SHOTS).join(", ")})`); process.exit(2); }
  if (args.includes("--tune")) {
    for (const [label, s] of TUNE[name](shot)) {
      const rep = report(await simulate(s), s);
      const b0 = rep.bodies[0];
      console.log(label.padEnd(26), `upY=${b0.finalUpY} crossings=${b0.edgeOnCrossings} settle=${b0.settle_s} hit=${rep.pairs[0]?.firstTouch_s} pen=${rep.pairs[0]?.maxPenetration_mesh_cm}/${rep.pairs[0]?.maxPenetration_rapier_cm}`, rep.fails.length ? `FAIL ${rep.fails.join("; ")}` : "OK");
    }
    return;
  }
  const out = arg("--out", fileURLToPath(new URL(`../assets/poses-${name}.json`, import.meta.url)));
  const sim = simulate(shot);
  const s = await sim;
  const rep = report(s, shot);
  const json = JSON.stringify({
    shot: name, step: shot.step, count: s.B[0].frames.length,
    contact: { bodies: rep.bodies, pairs: rep.pairs },
    bodies: s.B.map((b) => ({ name: b.spec.name, shape: b.spec.shape, frames: b.frames })),
  });
  writeFileSync(out, json + "\n");
  console.log(`poses -> ${out} (${s.B.length} bodies x ${s.B[0].frames.length} poses)`);
  for (const b of rep.bodies) console.log("body", JSON.stringify(b));
  for (const p of rep.pairs) console.log("pair", JSON.stringify(p));
  if (rep.fails.length) { console.error("CONTACT CHECK FAILED:\n  " + rep.fails.join("\n  ")); process.exit(1); }
  console.log("CONTACT CHECK OK");
}

if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) main();
