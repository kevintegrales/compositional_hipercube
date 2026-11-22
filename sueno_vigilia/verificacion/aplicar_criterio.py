"""Aplica los veredictos de la verificación de criterio (Fase 5) a sueno_vigilia/extraccion/*.json.
Determinista. Reglas:
  confirmado            -> sin cambios (se anota en verificacion/verificacion_sv.csv)
  bajar_a_sugerido      -> certeza = sugerido; se agrega 'verificacion: <motivo>' a la nota
  direccion_incorrecta  -> certeza = sugerido; direccion = 'mixto'; nota con el motivo (no se invierte a ciegas)
Escribe verificacion/verificacion_sv.csv con todos los veredictos. Uso: python3 sueno_vigilia/verificacion/aplicar_criterio.py
"""
import csv
import glob
import json
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
V = RAIZ / "sueno_vigilia" / "verificacion"


def main():
    veredictos = {}
    for f in sorted(glob.glob(str(V / "criterio_lote[0-9].csv"))):
        for r in csv.DictReader(open(f, encoding="utf-8")):
            veredictos[r["cmo_id"].strip()] = r
    cambios = Counter()
    por_paper = {}
    for cid, r in veredictos.items():
        por_paper.setdefault(cid.rsplit("_m", 1)[0], []).append((cid, r))
    for pid, lst in por_paper.items():
        ruta = RAIZ / "sueno_vigilia" / "extraccion" / f"{pid}.json"
        if not ruta.exists():
            print("sin JSON:", pid)
            continue
        d = json.load(open(ruta, encoding="utf-8"))
        idx = {m["id"]: m for m in d["sv"]["cmo"]}
        for cid, r in lst:
            m = idx.get(cid)
            if m is None:
                print("fila no encontrada:", cid)
                continue
            v = r["veredicto"].strip()
            cambios[v] += 1
            if v == "confirmado":
                continue
            m["certeza"] = "sugerido"
            if v == "direccion_incorrecta":
                m["direccion"] = "mixto"
            nota = f"verificación Fase 5 ({v}, condición {r.get('condicion_fallida', '')}): {r.get('motivo', '')}"
            m["nota"] = (m.get("nota", "") + " || " + nota).strip(" |")
        json.dump(d, open(ruta, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    with open(V / "verificacion_sv.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["cmo_id", "veredicto", "condicion_fallida", "motivo", "cita"])
        w.writeheader()
        for cid in sorted(veredictos):
            r = veredictos[cid]
            w.writerow({k: r.get(k, "") for k in w.fieldnames})
    print("Veredictos:", dict(cambios), "· total", sum(cambios.values()))
    print("Condición fallida:", dict(Counter(r.get("condicion_fallida", "") for r in veredictos.values()
                                             if r["veredicto"] != "confirmado")))


if __name__ == "__main__":
    main()
