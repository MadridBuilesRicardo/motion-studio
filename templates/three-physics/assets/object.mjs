// Shared shape definitions: the SAME geometry feeds the physics colliders (bake, Node)
// and the rendered meshes (browser). Units: centimetres, y up, table top at y = 0.
// THREE is passed in so this file runs unchanged in Node and in the browser.
//
// Two shape kinds:
//   slab — rounded rectangle in plan with a round bevel on every edge (phone, tile, pill).
//          A pill is a slab whose plan corner radius is half its width (stadium) and whose
//          bevel is close to half its thickness (fully round rim).
//   ball — sphere.

export const SHAPES = {
  phone: { kind: "slab", width: 7.15, length: 14.7, thickness: 0.8, cornerRadius: 0.7, bevel: 0.3 },
  tile:  { kind: "slab", width: 6.4, length: 9.0, thickness: 0.9, cornerRadius: 1.1, bevel: 0.35 },
  pill:  { kind: "slab", width: 5.0, length: 11.5, thickness: 2.0, cornerRadius: 1.6, bevel: 0.9, bevelSegments: 10, curveSegments: 16 },
  ball:  { kind: "ball", radius: 0.5 },
};

// Back-compat with the single-phone template.
export const OBJECT = SHAPES.phone;

// Rounded-rectangle slab with bevelled edges, centred at the origin.
// Face A (+y local) is the "front" (screen / label A); face B (-y) is the back.
export function buildBodyGeometry(THREE, o = OBJECT) {
  if (o.kind === "ball") return new THREE.SphereGeometry(o.radius, 48, 32);
  const w = o.width - 2 * o.bevel, l = o.length - 2 * o.bevel;
  const r = Math.min(o.cornerRadius, w / 2 - 1e-4, l / 2 - 1e-4);
  const s = new THREE.Shape();
  s.moveTo(-w / 2 + r, -l / 2);
  s.lineTo(w / 2 - r, -l / 2);
  s.absarc(w / 2 - r, -l / 2 + r, r, -Math.PI / 2, 0, false);
  s.lineTo(w / 2, l / 2 - r);
  s.absarc(w / 2 - r, l / 2 - r, r, 0, Math.PI / 2, false);
  s.lineTo(-w / 2 + r, l / 2);
  s.absarc(-w / 2 + r, l / 2 - r, r, Math.PI / 2, Math.PI, false);
  s.lineTo(-w / 2, -l / 2 + r);
  s.absarc(-w / 2 + r, -l / 2 + r, r, Math.PI, Math.PI * 1.5, false);
  const g = new THREE.ExtrudeGeometry(s, {
    depth: Math.max(1e-3, o.thickness - 2 * o.bevel),
    bevelEnabled: true,
    bevelThickness: o.bevel,
    bevelSize: o.bevel,
    bevelSegments: o.bevelSegments ?? 4,
    curveSegments: o.curveSegments ?? 10,
  });
  // Shape lies in XY with extrusion along +z: turn it so thickness runs along y.
  g.rotateX(-Math.PI / 2);
  g.computeBoundingBox();
  const c = new THREE.Vector3();
  g.boundingBox.getCenter(c);
  g.translate(-c.x, -c.y, -c.z);
  g.computeVertexNormals();
  return g;
}

// Collider = exact union of rounded parts (Minkowski sum of the flat core and a sphere of
// radius `bevel`), so physics touches the table exactly where the rendered mesh does.
// Rapier's convexHull of the extruded mesh gave wrong mass and sank through the table
// (rapier3d-compat 0.21, 840 near-coplanar points): don't use it for thin bevelled slabs.
export function colliderParts(o = OBJECT) {
  if (o.kind === "ball") return [{ type: "ball", args: [o.radius], at: [0, 0, 0] }];
  const b = o.bevel;
  const hx = o.width / 2 - b, hy = Math.max(1e-3, o.thickness / 2 - b), hz = o.length / 2 - b;
  const r = Math.min(o.cornerRadius, hx, hz);
  const cx = hx - r, cz = hz - r;
  const parts = [];
  if (cz > 1e-4) parts.push({ type: "roundCuboid", args: [hx, hy, cz, b], at: [0, 0, 0] });
  if (cx > 1e-4) parts.push({ type: "roundCuboid", args: [cx, hy, hz, b], at: [0, 0, 0] });
  // corner discs (when cx = 0 the two discs per end coincide: keep one)
  const xs = cx > 1e-4 ? [cx, -cx] : [0];
  for (const z of [cz, -cz]) for (const x of xs) parts.push({ type: "roundCylinder", args: [hy, r, b], at: [x, 0, z] });
  return parts;
}

// Mass properties set once by hand (overlapping colliders would double-count mass).
export function massProps(m = 1, o = OBJECT) {
  if (o.kind === "ball") { const i = 0.4 * m * o.radius * o.radius; return { mass: m, inertia: [i, i, i] }; }
  const { width: W, thickness: T, length: L } = o;
  return { mass: m, inertia: [(m / 12) * (T * T + L * L), (m / 12) * (W * W + L * L), (m / 12) * (W * W + T * T)] };
}

// Unique vertex positions of the rendered body (used by the contact check).
export function meshPoints(THREE, o = OBJECT) {
  const pos = buildBodyGeometry(THREE, o).getAttribute("position");
  const seen = new Set(), out = [];
  for (let i = 0; i < pos.count; i++) {
    const p = [pos.getX(i), pos.getY(i), pos.getZ(i)].map((v) => Math.round(v * 1e5) / 1e5);
    const k = p.join(",");
    if (!seen.has(k)) { seen.add(k); out.push(...p); }
  }
  return new Float32Array(out);
}
