// Three.js scene that renders a baked rigid-body simulation as a pure function of film time t.
// Contract (motion-video-kit three-js-patterns.md): build everything once, then
//   render(t) -> sets every transform from t only and draws one frame
//   anchors(t) -> screen-space points (px) for HTML overlays
// No RAF loop, no clock, no physics at render time: the pose comes from poses.json.
import * as THREE from "three";
import { RoomEnvironment } from "./vendor/RoomEnvironment.js";
import { OBJECT, buildBodyGeometry } from "./object.mjs";

export const FILM = {
  width: 1080,
  height: 1920,
  dropAt: 0.2,     // film second where the simulation starts
  slowmo: 0.55,    // film -> sim time scale (1 = real time)
  stage: "#F1EBFB", // brand lav-200 (measured after tone mapping, see RECETA)
};

const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const smoother = (x) => { x = clamp(x); return x * x * x * (x * (x * 6 - 15) + 10); };

// Rounded rectangle in XY (used for the screen and the camera bump).
function roundedRect(w, h, r) {
  const s = new THREE.Shape();
  s.moveTo(-w / 2 + r, -h / 2);
  s.lineTo(w / 2 - r, -h / 2);
  s.absarc(w / 2 - r, -h / 2 + r, r, -Math.PI / 2, 0, false);
  s.lineTo(w / 2, h / 2 - r);
  s.absarc(w / 2 - r, h / 2 - r, r, 0, Math.PI / 2, false);
  s.lineTo(-w / 2 + r, h / 2);
  s.absarc(-w / 2 + r, h / 2 - r, r, Math.PI / 2, Math.PI, false);
  s.lineTo(-w / 2, -h / 2 + r);
  s.absarc(-w / 2 + r, -h / 2 + r, r, Math.PI, Math.PI * 1.5, false);
  return s;
}

// ShapeGeometry UVs are in shape units: remap to 0..1, with "cover" crop for the image aspect.
function fitUV(geo, w, h, imgAspect) {
  const uv = geo.getAttribute("uv"), pos = geo.getAttribute("position");
  const planeAspect = w / h;
  let sx = 1, sy = 1;
  if (imgAspect > planeAspect) sx = planeAspect / imgAspect; else sy = imgAspect / planeAspect;
  for (let i = 0; i < uv.count; i++) {
    const u = pos.getX(i) / w + 0.5, v = pos.getY(i) / h + 0.5;
    uv.setXY(i, 0.5 + (u - 0.5) * sx, 0.5 + (v - 0.5) * sy);
  }
  uv.needsUpdate = true;
}

// Soft radial blob for the contact shadow (canvas 2D, built once => deterministic).
function blobTexture() {
  const c = document.createElement("canvas");
  c.width = c.height = 256;
  const g = c.getContext("2d");
  const grd = g.createRadialGradient(128, 128, 0, 128, 128, 128);
  grd.addColorStop(0, "rgba(30,20,45,1)");
  grd.addColorStop(0.6, "rgba(30,20,45,0.8)");
  grd.addColorStop(1, "rgba(30,20,45,0)");
  g.fillStyle = grd;
  g.fillRect(0, 0, 256, 256);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
}

export async function createScene(canvas, { poses, screenUrl }) {
  const { width: W, height: H } = FILM;
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true, alpha: false });
  renderer.setPixelRatio(1);
  renderer.setSize(W, H, false);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.NeutralToneMapping; // keeps brand hues closer than ACES
  renderer.toneMappingExposure = 1.0;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.VSMShadowMap; // VSM: blur radius can grow with height (soft penumbra)

  const scene = new THREE.Scene();
  scene.background = new THREE.Color(FILM.stage);
  const pmrem = new THREE.PMREMGenerator(renderer);
  const envRT = pmrem.fromScene(new RoomEnvironment(), 0.04); // once, never per frame
  scene.environment = envRT.texture;
  scene.environmentIntensity = 0.4;

  // Studio light: soft key top-left (casts the shadow), cool fill, warm rim from behind.
  scene.add(new THREE.HemisphereLight(0xffffff, 0xd9cdf0, 0.45));
  const key = new THREE.DirectionalLight(0xffffff, 3.4);
  key.position.set(-18, 46, 14);
  key.castShadow = true;
  key.shadow.mapSize.set(2048, 2048);
  key.shadow.camera.left = -22; key.shadow.camera.right = 22;
  key.shadow.camera.top = 22; key.shadow.camera.bottom = -22;
  key.shadow.camera.near = 5; key.shadow.camera.far = 120;
  key.shadow.bias = -0.0004; key.shadow.normalBias = 0.02;
  key.shadow.blurSamples = 16;
  scene.add(key, key.target);
  const rim = new THREE.DirectionalLight(0xfff1e0, 1.1);
  rim.position.set(16, 12, -30);
  scene.add(rim);

  // Table: brand lavender, receives the key shadow.
  const table = new THREE.Mesh(
    new THREE.PlaneGeometry(400, 400),
    new THREE.MeshStandardMaterial({ color: FILM.stage, roughness: 0.92, metalness: 0 }),
  );
  table.rotation.x = -Math.PI / 2;
  table.receiveShadow = true;
  scene.add(table);

  // Contact shadow: darkens the gap under the object, fades with height (pure function of pose).
  const contact = new THREE.Mesh(
    new THREE.PlaneGeometry(OBJECT.width * 1.12, OBJECT.length * 1.06),
    new THREE.MeshBasicMaterial({ map: blobTexture(), transparent: true, depthWrite: false, opacity: 0.5 }),
  );
  contact.position.y = 0.002;
  const flatX = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), -Math.PI / 2);
  const upY = new THREE.Vector3(0, 1, 0), headQ = new THREE.Quaternion(), head = new THREE.Vector3();
  scene.add(contact);

  // Object: body + screen (real UI capture as texture) + camera bump on the back.
  const phone = new THREE.Group();
  const body = new THREE.Mesh(
    buildBodyGeometry(THREE, OBJECT),
    new THREE.MeshPhysicalMaterial({ color: 0x24222b, metalness: 0.65, roughness: 0.34, clearcoat: 0.6, clearcoatRoughness: 0.25 }),
  );
  body.castShadow = true;
  phone.add(body);

  const screenTex = await new THREE.TextureLoader().loadAsync(screenUrl);
  screenTex.colorSpace = THREE.SRGBColorSpace;
  screenTex.anisotropy = 8;
  const sw = OBJECT.width - 0.5, sh = OBJECT.length - 0.5;
  const screenGeo = new THREE.ShapeGeometry(roundedRect(sw, sh, 0.75), 16);
  fitUV(screenGeo, sw, sh, screenTex.image.width / screenTex.image.height);
  screenGeo.rotateX(-Math.PI / 2); // shape +y (image top) -> local -z
  const screen = new THREE.Mesh(
    screenGeo,
    new THREE.MeshStandardMaterial({ color: 0x000000, emissive: 0xffffff, emissiveMap: screenTex, roughness: 0.12, metalness: 0, envMapIntensity: 0.35 }),
  );
  screen.position.y = OBJECT.thickness / 2 + 0.004;
  phone.add(screen);

  const bumpGeo = new THREE.ExtrudeGeometry(roundedRect(3.0, 3.0, 0.8), { depth: 0.12, bevelEnabled: true, bevelThickness: 0.05, bevelSize: 0.05, bevelSegments: 3 });
  bumpGeo.rotateX(Math.PI / 2); // extrude toward -y (the back)
  const bump = new THREE.Mesh(bumpGeo, new THREE.MeshPhysicalMaterial({ color: 0x2e2c36, metalness: 0.5, roughness: 0.2, clearcoat: 1 }));
  bump.position.set(OBJECT.width / 2 - 2.0, -OBJECT.thickness / 2, -OBJECT.length / 2 + 2.0);
  bump.castShadow = true;
  phone.add(bump);
  const lensMat = new THREE.MeshPhysicalMaterial({ color: 0x08080c, metalness: 0.2, roughness: 0.05, clearcoat: 1 });
  for (const [dx, dz] of [[-0.62, -0.62], [0.62, 0], [-0.62, 0.62]]) {
    const lens = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.5, 0.14, 32), lensMat);
    lens.position.set(bump.position.x + dx, -OBJECT.thickness / 2 - 0.22, bump.position.z + dz);
    phone.add(lens);
  }
  scene.add(phone);

  // ---- baked poses -> pose(t) --------------------------------------------------------
  const P = poses.frames, step = poses.step;
  const qa = new THREE.Quaternion(), qb = new THREE.Quaternion();
  function simTime(t) { return Math.max(0, t - FILM.dropAt) * FILM.slowmo; }
  function samplePose(s, outPos, outQuat) {
    const x = clamp(s / step, 0, P.length - 1);
    const i = Math.min(Math.floor(x), P.length - 2), f = x - i;
    const a = P[i], b = P[i + 1];
    outPos.set(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f);
    qa.set(a[3], a[4], a[5], a[6]); qb.set(b[3], b[4], b[5], b[6]);
    outQuat.slerpQuaternions(qa, qb, f);
  }

  // Camera framed on the resting pose (derived from the bake, so a re-bake re-frames itself).
  const camera = new THREE.PerspectiveCamera(30, W / H, 1, 400);
  const last = P[P.length - 1];
  const rest = new THREE.Vector3(last[0], last[1], last[2]);
  const restQ = new THREE.Quaternion(last[3], last[4], last[5], last[6]);
  const fwd = new THREE.Vector3(0, 0, -1).applyQuaternion(restQ); // screen top direction
  const yaw = Math.atan2(-fwd.x, -fwd.z);
  function poseCamera(t) {
    const push = smoother((t - 1.4) / 3.6);              // slow push-in after the landing
    const dist = 54 - 7 * push, pitch = THREE.MathUtils.degToRad(58 - 4 * push);
    const orbit = yaw + THREE.MathUtils.degToRad(-6 + 5 * push);
    // shift the look-at toward the screen top so the object sits in the lower 2/3 under the headline
    const target = new THREE.Vector3(rest.x + fwd.x * 3.4, 0, rest.z + fwd.z * 3.4);
    camera.position.set(
      target.x + Math.sin(orbit) * Math.cos(pitch) * dist,
      target.y + Math.sin(pitch) * dist,
      target.z + Math.cos(orbit) * Math.cos(pitch) * dist,
    );
    camera.up.set(0, 1, 0);
    camera.lookAt(target);
    camera.updateMatrixWorld();
  }

  const pos = new THREE.Vector3(), quat = new THREE.Quaternion();
  function pose(t) {
    samplePose(simTime(t), pos, quat);
    phone.position.copy(pos);
    phone.quaternion.copy(quat);
    // contact shadow follows the object on the table; strongest when the object touches it
    const h = Math.max(0, pos.y - OBJECT.thickness / 2);
    contact.position.x = pos.x; contact.position.z = pos.z;
    // blob follows the object's current heading: q = yaw(about world y) * lay-flat
    head.set(0, 0, -1).applyQuaternion(quat);
    contact.quaternion.copy(headQ.setFromAxisAngle(upY, Math.atan2(-head.x, -head.z))).multiply(flatX);
    contact.material.opacity = 0.42 * Math.exp(-h / 1.2);
    // penumbra grows with height like a real soft key (pure function of the pose)
    key.shadow.radius = 2 + h * 1.6;
    const sc = 1 + h / 8;
    contact.scale.set(sc, sc, 1);
    phone.updateMatrixWorld(true);
    poseCamera(t);
  }

  function render(t) { pose(t); renderer.render(scene, camera); }

  // Points on the object projected to screen pixels, for HTML anchored to the object.
  const local = {
    screenTopRight: new THREE.Vector3(sw / 2 - 0.4, OBJECT.thickness / 2, -sh / 2 + 3.2),
    screenCenter: new THREE.Vector3(0, OBJECT.thickness / 2, 0),
  };
  const v = new THREE.Vector3();
  function anchors(t) {
    pose(t);
    const out = {};
    for (const [k, p] of Object.entries(local)) {
      v.copy(p).applyMatrix4(phone.matrixWorld).project(camera);
      out[k] = { x: (v.x * 0.5 + 0.5) * W, y: (-v.y * 0.5 + 0.5) * H, visible: v.z < 1 };
    }
    return out;
  }

  await renderer.compileAsync(scene, camera);
  render(0);
  return { render, anchors, simTime };
}
