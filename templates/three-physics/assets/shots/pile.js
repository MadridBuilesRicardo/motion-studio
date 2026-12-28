// Shot "pile" (A): two brand tiles land, then the phone lands across them. One pose track per body.
import * as THREE from "three";
import { createStage, buildPhone, smoother, clamp } from "../stage.js";
import { SHAPES, buildBodyGeometry } from "../object.mjs";

export const COPY = { l1: "Tu asistente", l2: "ahora vende.", chip: "Tu catálogo, <b>dentro del chat</b>" };
export const FILM = { dropAt: 0.3, slowmo: 0.4 };
const out3 = (x) => 1 - Math.pow(1 - clamp(x), 3);
const TILE_COLORS = { tileA: 0x572d88, tileB: 0x6c2bd9 }; // brand purple / violet

export async function build(canvas, poses) {
  const st = createStage(canvas);
  let phone = null;
  for (const b of poses.bodies) {
    let obj;
    if (b.shape === "phone") obj = phone = await buildPhone(st, "assets/ui/screen.jpg");
    else {
      obj = new THREE.Mesh(buildBodyGeometry(THREE, SHAPES[b.shape]),
        new THREE.MeshPhysicalMaterial({ color: TILE_COLORS[b.name] ?? 0xd8cfe9, roughness: 0.45, metalness: 0, clearcoat: 0.5, clearcoatRoughness: 0.3 }));
    }
    // tiles also receive shadows: the phone resting on them must darken them, or it looks pasted on
    obj.traverse((m) => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = b.shape !== "phone"; } });
    st.addBody(obj, b.frames, b.shape);
  }
  // Camera framed on the centroid of all resting bodies (a re-bake re-frames itself).
  const c = new THREE.Vector3();
  for (const b of poses.bodies) { const f = b.frames.at(-1); c.x += f[0] / poses.bodies.length; c.z += f[2] / poses.bodies.length; }
  const simTime = (t) => Math.max(0, t - FILM.dropAt) * FILM.slowmo;
  function pose(t) {
    st.poseAll(simTime(t), poses.step);
    const push = smoother((t - 1.4) / 3.6);
    st.aim(new THREE.Vector3(c.x, 0, c.z - 3.5), { yaw: THREE.MathUtils.degToRad(-8 + 6 * push), pitch: THREE.MathUtils.degToRad(60 - 4 * push), dist: 70 - 8 * push });
  }
  const anchor = new THREE.Vector3(SHAPES.phone.width / 2 - 0.65, SHAPES.phone.thickness / 2, -SHAPES.phone.length / 2 + 3.2);
  await st.renderer.compileAsync(st.scene, st.camera);
  const CHIP_AT = 2.3;
  return {
    render(t) { pose(t); st.render(); },
    overlay(t, el) {
      pose(t);
      const p = st.project(phone, anchor), on = out3((t - CHIP_AT) / 0.45);
      const cx = 984 - el.chipW + 40, cy = p.y - 220;
      el.chip.style.transform = `translate(${cx - 40}px, ${cy - 50 + 24 * (1 - on)}px) scale(${0.92 + 0.08 * on})`;
      el.chip.style.opacity = on.toFixed(4);
      const len = Math.abs(p.y - cy) + 20;
      el.path.setAttribute("d", `M${p.x.toFixed(2)} ${p.y.toFixed(2)} L${p.x.toFixed(2)} ${(cy + 20).toFixed(2)}`);
      el.path.style.strokeDasharray = len.toFixed(2);
      el.path.style.strokeDashoffset = (len * (1 - out3((t - CHIP_AT + 0.15) / 0.35))).toFixed(2);
      el.dot.setAttribute("cx", p.x.toFixed(2)); el.dot.setAttribute("cy", p.y.toFixed(2));
      el.dot.style.opacity = out3((t - CHIP_AT + 0.2) / 0.2).toFixed(4);
    },
  };
}
