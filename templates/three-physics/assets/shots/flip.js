// Shot "flip" (B): 3D version of "Golpe que voltea la píldora". A ball in a low arc hits the pill,
// the pill flips once and lands with face B up. The visible state is a pure function of the
// baked orientation: face A / face B are two real faces, and the HTML state chip swaps exactly
// when the pill passes edge-on (local up · world up changes sign), never on a timer.
import * as THREE from "three";
import { createStage, roundedRect, smoother, clamp } from "../stage.js";
import { SHAPES, buildBodyGeometry } from "../object.mjs";

export const COPY = { l1: "Un golpe,", l2: "un estado nuevo.", chip: "" };
export const FILM = { dropAt: 0.2, slowmo: 0.35 };
// The two faces of the pill: generic workflow states, no product claims.
export const FACES = {
  A: { text: "Pendiente", ink: "#5A5A66", dot: "#9A9AA6", bg: "#FFFFFF" },
  B: { text: "Aprobado", ink: "#15803D", dot: "#22C55E", bg: "#DCFCE7" },
};

// Label texture drawn once (after fonts load) => deterministic.
function labelTexture(face, wPx, hPx) {
  const c = document.createElement("canvas");
  c.width = wPx; c.height = hPx;
  const g = c.getContext("2d");
  g.fillStyle = face.bg; g.fillRect(0, 0, wPx, hPx);
  g.font = `600 ${Math.round(hPx * 0.5)}px Geist`;
  g.textBaseline = "middle";
  const tw = g.measureText(face.text).width, dotR = hPx * 0.11, gap = hPx * 0.18;
  const x0 = (wPx - (tw + dotR * 2 + gap)) / 2;
  g.fillStyle = face.dot; g.beginPath(); g.arc(x0 + dotR, hPx / 2, dotR, 0, Math.PI * 2); g.fill();
  g.fillStyle = face.ink; g.fillText(face.text, x0 + dotR * 2 + gap, hPx / 2 + hPx * 0.02);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return t;
}

// Flat label on one face of the pill. Local frame: long axis = z. right/up/normal are local vectors.
function faceLabel(o, face, right, up, normal) {
  const w = o.length - 2 * o.bevel - 0.5, h = o.width - 2 * o.bevel - 0.3;
  const geo = new THREE.ShapeGeometry(roundedRect(w, h, h / 2), 24);
  const uv = geo.getAttribute("uv"), pos = geo.getAttribute("position");
  for (let i = 0; i < uv.count; i++) uv.setXY(i, pos.getX(i) / w + 0.5, pos.getY(i) / h + 0.5);
  geo.applyMatrix4(new THREE.Matrix4().makeBasis(right, up, normal));
  geo.translate(normal.x * (o.thickness / 2 + 0.004), normal.y * (o.thickness / 2 + 0.004), normal.z * (o.thickness / 2 + 0.004));
  const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: labelTexture(face, 2048, Math.round(2048 * h / w)), roughness: 0.35, metalness: 0, envMapIntensity: 0.5 }));
  return m;
}

export async function build(canvas, poses) {
  await document.fonts.load("600 100px Geist");
  const st = createStage(canvas);
  let pill = null;
  for (const b of poses.bodies) {
    const o = SHAPES[b.shape];
    let obj;
    if (b.shape === "pill") {
      obj = pill = new THREE.Group();
      const body = new THREE.Mesh(buildBodyGeometry(THREE, o), new THREE.MeshPhysicalMaterial({ color: 0xece6f3, roughness: 0.3, metalness: 0, clearcoat: 0.8, clearcoatRoughness: 0.2 }));
      body.castShadow = true;
      obj.add(body);
      const X = new THREE.Vector3(1, 0, 0), Y = new THREE.Vector3(0, 1, 0), Z = new THREE.Vector3(0, 0, 1);
      obj.add(faceLabel(o, FACES.A, Z, X, Y));                                        // face A: normal +y
      obj.add(faceLabel(o, FACES.B, Z, X.clone().negate(), Y.clone().negate()));      // face B: normal -y
    } else {
      obj = new THREE.Mesh(buildBodyGeometry(THREE, o), new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: 0.4, metalness: 0, clearcoat: 0.3 }));
      obj.castShadow = true;
    }
    st.addBody(obj, b.frames, b.shape);
  }
  const simTime = (t) => Math.max(0, t - FILM.dropAt) * FILM.slowmo;
  const restZ = poses.bodies.find((b) => b.shape === "pill").frames.at(-1)[2];
  function pose(t) {
    st.poseAll(simTime(t), poses.step);
    const push = smoother((t - 1.6) / 3.4);
    // three-quarter view from the left so the hit on the far rim is visible; frames start and rest
    st.aim(new THREE.Vector3(0, 0, restZ * 0.5 - 3.5), { yaw: THREE.MathUtils.degToRad(-28 + 6 * push), pitch: THREE.MathUtils.degToRad(58 - 3 * push), dist: 84 - 6 * push });
  }
  const upW = new THREE.Vector3();
  // State as a function of the baked orientation only.
  function state(t) {
    pose(t);
    upW.set(0, 1, 0).applyQuaternion(pill.quaternion);
    return upW.y >= 0 ? "A" : "B";
  }
  await st.renderer.compileAsync(st.scene, st.camera);
  return {
    render(t) { pose(t); st.render(); },
    state,
    overlay(t, el) {
      const s = state(t), f = FACES[s];
      if (el.chip.dataset.state !== s) {
        el.chip.dataset.state = s;
        el.chip.innerHTML = `<i style="background:${f.dot}"></i>Estado: <b style="color:${f.ink}">${f.text}</b>`;
      }
      const on = clamp((t - 0.05) / 0.3);
      el.chip.style.transform = `translate(96px, ${470 + 16 * (1 - on)}px)`;
      el.chip.style.opacity = on.toFixed(4);
      el.path.setAttribute("d", "M0 0"); el.dot.style.opacity = "0";
    },
  };
}
