"""Une verificacion/parcial/*.csv en verificacion/verificacion.csv (columnas: afirmacion, paper_id,
ubicacion, estado, nota). Repara filas con comas sin comillar en la afirmación (el campo paper_id
delimita). Determinista. Uso: python3 verificacion/unir.py"""
import csv, glob
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ESTADOS = {"verificada", "corregida", "no encontrada"}
filas, problemas = [], []
for f in sorted(glob.glob(str(RAIZ / "verificacion" / "parcial" / "*.csv"))):
    pid = Path(f).stem
    for i, r in enumerate(csv.reader(open(f, encoding="utf-8"))):
        if i == 0:
            continue
        if len(r) != 5 or r[1] != pid:
            if pid in r:
                k = r.index(pid)
                r = [",".join(r[:k]), pid] + r[k + 1:]
        resto = r[2:]
        j = next((k for k, v in enumerate(resto) if v in ESTADOS), None)
        if j is not None:
            r = r[:2] + [",".join(resto[:j]), resto[j], ",".join(resto[j + 1:])]
        else:
            r = (r + [""] * 5)[:5]
        if r[3] not in ESTADOS:
            problemas.append((f, i, r))
            continue
        filas.append(dict(zip(["afirmacion", "paper_id", "ubicacion", "estado", "nota"], r)))
with open(RAIZ / "verificacion" / "verificacion.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["afirmacion", "paper_id", "ubicacion", "estado", "nota"])
    w.writeheader()
    w.writerows(filas)
print(Counter(r["estado"] for r in filas), len(filas), "filas;", len(problemas), "con problemas")
for p in problemas:
    print(p)
