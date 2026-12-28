// Shot definitions for the bake. One entry per shot; bodies are created in array order
// (fixed order => same solver order => same bytes). Units: cm, s, kg-ish (relative).
//
// Body fields: name, shape (key of SHAPES), mass, start {pos, eulerXYZ}, linvel, angvel,
//   friction, restitution, linearDamping, angularDamping,
//   expectUp: +1 | -1 (slab must end with face A / face B up), minUp (default 0.99),
//   flips: exact number of times the slab passes edge-on (face A <-> face B), optional.

const base = {
  step: 1 / 60,            // fixed physics step (s). Never variable.
  gravity: -981,           // cm/s^2
  table: { friction: 0.7, restitution: 0.3 },
  settleSpeed: 0.5,        // cm/s  below this (linear) ...
  settleSpin: 0.05,        // rad/s ... and this (angular) a body counts as resting
  tol: 0.02,               // cm: max penetration and max gap at rest (0.2 mm)
};

export const SHOTS = {
  // Original template shot: one phone drops, flips face up, settles.
  drop: {
    ...base,
    duration: 4.0,
    settleSpin: Infinity, // original check used linear speed only
    bodies: [{
      name: "phone", shape: "phone", mass: 1,
      start: { pos: [0.6, 30, -1.5], eulerXYZ: [0.2, 0.0, Math.PI - 0.2] },
      linvel: [0, -40, 0.8], angvel: [0.4, 0.0, 19.0],
      friction: 0.45, restitution: 0.32, linearDamping: 0.05, angularDamping: 0.25,
      expectUp: +1,
    }],
  },

  // A) several bodies: two tiles land first, the phone lands on/against them.
  pile: {
    ...base,
    duration: 4.0,
    // Body-on-body impacts at 1/60 sank up to 1.3 cm with Rapier defaults. 8 fixed substeps
    // per recorded step + 1 cm contact prediction + 8 solver iterations keep every pair < 0.2 mm.
    solver: { substeps: 8, predict: 1, iterations: 8 },
    bodies: [
      { name: "tileA", shape: "tile", mass: 0.6,
        start: { pos: [-4.2, 9, 2.0], eulerXYZ: [0.35, 0.5, 0.25] },
        linvel: [0, -20, 0], angvel: [2.0, 0, -3.0],
        friction: 0.5, restitution: 0.25, linearDamping: 0.05, angularDamping: 0.3, expectUp: +1 },
      { name: "tileB", shape: "tile", mass: 0.6,
        start: { pos: [4.0, 15, -2.5], eulerXYZ: [-0.3, -0.45, -0.2] },
        linvel: [0, -25, 0], angvel: [-1.5, 0, 2.5],
        friction: 0.5, restitution: 0.25, linearDamping: 0.05, angularDamping: 0.3, expectUp: +1 },
      { name: "phone", shape: "phone", mass: 1,
        start: { pos: [0.4, 30, 0.0], eulerXYZ: [0.15, 0.1, 0.2] },
        linvel: [0, -40, 0], angvel: [0.6, 0, -1.2],
        friction: 0.45, restitution: 0.3, linearDamping: 0.05, angularDamping: 0.25, expectUp: +1, minUp: 0.9 },
    ],
  },

  // B) pill flip: the pill rests on the table; a small ball comes in on a low arc with backspin
  // (a "draw shot"), hits the lower round rim, lifts the near edge and flips the pill once.
  // Found with `--tune` (see TUNE.flip): topspin or no spin only shoves the pill; backspin flips it.
  flip: {
    ...base,
    duration: 4.0,
    table: { friction: 1.0, restitution: 0.3 },
    solver: { substeps: 8, predict: 1, iterations: 8 },
    bodies: [
      { name: "pill", shape: "pill", mass: 1,
        start: { pos: [0, 1.0, 0], eulerXYZ: [0, Math.PI / 2, 0] }, // long axis along x, face A up
        linvel: [0, 0, 0], angvel: [0, 0, 0],
        friction: 1.0, restitution: 0.2, linearDamping: 0.05, angularDamping: 0.2,
        expectUp: -1, flips: 1 },
      { name: "ball", shape: "ball", mass: 0.75,
        start: { pos: [0, 0.55, -40], eulerXYZ: [0, 0, 0] },
        linvel: [0, 45, 300], angvel: [-800, 0, 0],
        friction: 1.0, restitution: 0.3, linearDamping: 0.2, angularDamping: 2.0 },
    ],
  },
};
