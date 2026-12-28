#!/usr/bin/env python3
"""Guardián de presupuesto de fal.ai por video (tope duro USD 5, repeticiones incluidas).

  fal_budget.py start  <proyecto> [--cap 5]     guarda el saldo inicial en <proyecto>/docs/budget.json
  fal_budget.py check  <proyecto> <costo_previsto>   sale con código 1 si gastado + previsto > tope
  fal_budget.py status <proyecto>               gastado, restante, tope

La key se lee de archivo (FAL_KEY_FILE o ~/.config/motion-studio/fal.key), nunca del comando.
Precios MEDIDOS (nov-2026, por saldo): MiniMax H3 Turbo 768P 5 s ≈ 0,09 · Kling 2.6 Pro 5 s ≈ 0,59 (no 0,35 de lista) ·
Flux Kontext ≈ 0,04 · Kontext multi ≈ 0,08 · Flux Ultra ≈ 0,06.
"""
import json, os, sys, urllib.request, pathlib
KEYF = os.environ.get("FAL_KEY_FILE") or os.path.expanduser("~/.config/motion-studio/fal.key")
def balance():
    k = open(KEYF).read().strip()
    r = urllib.request.Request("https://api.fal.ai/v1/account/billing?expand=credits", headers={"Authorization": "Key " + k})
    return float(json.load(urllib.request.urlopen(r, timeout=30))["credits"]["current_balance"])
def main():
    if len(sys.argv) < 3: print(__doc__); sys.exit(2)
    cmd, proj = sys.argv[1], pathlib.Path(sys.argv[2]); f = proj / "docs/budget.json"
    if cmd == "start":
        cap = float(sys.argv[sys.argv.index("--cap") + 1]) if "--cap" in sys.argv else 5.0
        f.parent.mkdir(parents=True, exist_ok=True); b = balance()
        f.write_text(json.dumps({"start_balance": b, "cap": cap}, indent=1)); print(f"inicio: saldo {b:.2f} · tope {cap:.2f}"); return
    d = json.loads(f.read_text()); spent = d["start_balance"] - balance(); rest = d["cap"] - spent
    if cmd == "status": print(f"gastado {spent:.2f} · restante {rest:.2f} · tope {d['cap']:.2f}"); return
    if cmd == "check":
        need = float(sys.argv[3])
        ok = spent + need <= d["cap"]
        print(f"{'OK' if ok else 'NO ALCANZA'} · gastado {spent:.2f} + previsto {need:.2f} vs tope {d['cap']:.2f} (restante {rest:.2f})")
        sys.exit(0 if ok else 1)
main()
