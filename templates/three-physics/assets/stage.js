// Shared studio stage for multi-body shots: renderer, light, table, contact shadows, pose tracks.
// Contract: build everything once; render(t) only moves transforms (without RAF, clocks or physics).
import * as THREE from "three";
import { RoomEnvironment } from "./vendor/RoomEnvironment.js";
import { SHAPES } from "./object.mjs";

export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const smoother = (x) => { x = clamp(x); return x * x * x * (x * (x * 6 - 15) + 10); };

export function roundedRect(w, h, r) {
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

export function createStage(canvas, { width = 1080, height = 1920, stage = "#F1EBFB" } = {}) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true, alpha: false });
  renderer.setPixelRatio(1);
  renderer.setSize(width, height, false);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.NeutralToneMapping;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.VSMShadowMap;

  const scene = new THREE.Scene();
  scene.background = new THREE.Color(stage);
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.environmentIntensity = 0.4;

  scene.add(new THREE.HemisphereLight(0xffffff, 0xd9cdf0, 0.45));
  const key = new THREE.DirectionalLight(0xffffff, 3.4);
  key.position.set(-18, 46, 14);
  key.castShadow = true;
  key.shadow.mapSize.set(2048, 2048);
  Object.assign(key.shadow.camera, { left: -30, right: 30, top: 30, bottom: -30, near: 5, far: 140 });
  key.shadow.bias = -0.0004; key.shadow.normalBias = 0.02; key.shadow.blurSamples = 16;
  scene.add(key, key.target);
  const rim = new THREE.DirectionalLight(0xfff1e0, 1.1);
  rim.position.set(16, 12, -30);
  scene.add(rim);

  const table = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), new THREE.MeshStandardMaterial({ color: stage, roughness: 0.92, metalness: 0 }));
  table.rotation.x = -Math.PI / 2;
  table.receiveShadow = true;
  scene.add(table);

  const camera = new THREE.PerspectiveCamera(30, width / height, 1, 500);
  const blob = blobTexture();
  const flatX = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), -Math.PI / 2);
  const upY = new THREE.Vector3(0, 1, 0);
  const tracked = [];

  // A body follows its baked track; a contact shadow follows it on the table.
  function addBody(object, track, shapeName) {
    const o = SHAPES[shapeName];
    const fw = o.kind === "ball" ? o.radius * 2.4 : o.width * 1.12, fl = o.kind === "ball" ? o.radius * 2.4 : o.length * 1.06;
    const contact = new THREE.Mesh(new THREE.PlaneGeometry(fw, fl), new THREE.MeshBasicMaterial({ map: blob, transparent: true, depthWrite: false, opacity: 0.5 }));
    contact.position.y = 0.002 + tracked.length * 0.0005; // fixed z-order between blobs
    contact.renderOrder = tracked.length;
    scene.add(object, contact);
    const half = o.kind === "ball" ? o.radius : o.thickness / 2;
    tracked.push({ object, track, contact, half, round: o.kind === "ball" });
  }

  const qa = new THREE.Quaternion(), qb = new THREE.Quaternion(), head = new THREE.Vector3(), headQ = new THREE.Quaternion();
  function sample(track, step, s, outPos, outQuat) {
    const P = track;
    const x = clamp(s / step, 0, P.length - 1);
    const i = Math.min(Math.floor(x), P.length - 2), f = x - i;
    const a = P[i], b = P[i + 1];
    outPos.set(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f);
    qa.set(a[3], a[4], a[5], a[6]); qb.set(b[3], b[4], b[5], b[6]);
    outQuat.slerpQuaternions(qa, qb, f);
  }

  // Place every body at sim time s (pure function of s).
  function poseAll(s, step) {
    let lowest = Infinity;
    for (const b of tracked) {
      sample(b.track, step, s, b.object.position, b.object.quaternion);
      const p = b.object.position;
      const h = Math.max(0, p.y - b.half);
      lowest = Math.min(lowest, h);
      b.contact.position.x = p.x; b.contact.position.z = p.z;
      if (!b.round) {
        head.set(0, 0, -1).applyQuaternion(b.object.quaternion);
        b.contact.quaternion.copy(headQ.setFromAxisAngle(upY, Math.atan2(-head.x, -head.z))).multiply(flatX);
      } else b.contact.quaternion.copy(flatX);
      b.contact.material.opacity = 0.42 * Math.exp(-h / 1.2);
      const sc = 1 + h / 8;
      b.contact.scale.set(sc, sc, 1);
      b.object.updateMatrixWorld(true);
    }
    key.shadow.radius = 2 + (lowest === Infinity ? 0 : lowest) * 1.6;
  }

  // Orbit camera around a table point: yaw (rad, about y), pitch (rad, down), distance (cm).
  function aim(target, { yaw, pitch, dist }) {
    camera.position.set(
      target.x + Math.sin(yaw) * Math.cos(pitch) * dist,
      target.y + Math.sin(pitch) * dist,
      target.z + Math.cos(yaw) * Math.cos(pitch) * dist,
    );
    camera.up.set(0, 1, 0);
    camera.lookAt(target);
    camera.updateMatrixWorld();
  }

  const v = new THREE.Vector3();
  function project(object, local) {
    v.copy(local).applyMatrix4(object.matrixWorld).project(camera);
    return { x: (v.x * 0.5 + 0.5) * width, y: (-v.y * 0.5 + 0.5) * height, visible: v.z < 1 };
  }

  return { THREE, renderer, scene, camera, key, addBody, poseAll, aim, project, render: () => renderer.render(scene, camera) };
}

// Phone with the real UI capture as its screen (same look as the single-drop template).
export async function buildPhone(stageCtx, screenUrl) {
  const o = SHAPES.phone;
  const { buildBodyGeometry } = await import("./object.mjs");
  const g = new THREE.Group();
  const body = new THREE.Mesh(buildBodyGeometry(THREE, o), new THREE.MeshPhysicalMaterial({ color: 0x24222b, metalness: 0.65, roughness: 0.34, clearcoat: 0.6, clearcoatRoughness: 0.25 }));
  body.castShadow = true;
  g.add(body);
  const tex = await new THREE.TextureLoader().loadAsync(screenUrl);
  tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const sw = o.width - 0.5, sh = o.length - 0.5;
  const geo = new THREE.ShapeGeometry(roundedRect(sw, sh, 0.75), 16);
  const uv = geo.getAttribute("uv"), pos = geo.getAttribute("position");
  const ia = tex.image.width / tex.image.height, pa = sw / sh;
  let sx = 1, sy = 1; if (ia > pa) sx = pa / ia; else sy = ia / pa;
  for (let i = 0; i < uv.count; i++) uv.setXY(i, 0.5 + (pos.getX(i) / sw) * sx, 0.5 + (pos.getY(i) / sh) * sy);
  geo.rotateX(-Math.PI / 2);
  const screen = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: 0x000000, emissive: 0xffffff, emissiveMap: tex, roughness: 0.12, metalness: 0, envMapIntensity: 0.35 }));
  screen.position.y = o.thickness / 2 + 0.004;
  g.add(screen);
  return g;
}
