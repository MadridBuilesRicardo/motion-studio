// Shot "drop": the original single-phone template, unchanged look (scene.js), multi-body poses file.
import { createScene } from "../scene.js";

export const COPY = { l1: "Tu asistente", l2: "ahora vende.", chip: "Tu catálogo, <b>dentro del chat</b>" };
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const out3 = (x) => 1 - Math.pow(1 - clamp(x), 3);

export async function build(canvas, poses) {
  const single = { step: poses.step, frames: poses.bodies[0].frames };
  const scene = await createScene(canvas, { poses: single, screenUrl: "assets/ui/screen.jpg" });
  const CHIP_AT = 2.3;
  return {
    render: (t) => scene.render(t),
    overlay(t, el) {
      const p = scene.anchors(t).screenTopRight, on = out3((t - CHIP_AT) / 0.45);
      const cx = 984 - el.chipW + 40, cy = p.y - 200;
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
