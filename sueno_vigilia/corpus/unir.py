"""Une sueno_vigilia/corpus/parcial/*.csv en sueno_vigilia/corpus/corpus_sv.csv. Determinista, sin LLM.
- Mueve a papers/ los PDF y .txt que los subagentes dejaron en otras carpetas.
- Duplicados: prevalece la fila con más evidencia (incluido sí > figura > sin_comparacion > resto);
  a igualdad, la que trae ubicación. Las decisiones del orquestador van en DECISIONES.
- Une los logs parciales en logs/busquedas.md (una sola vez por grupo).
Uso (desde la raíz): python3 sueno_vigilia/corpus/unir.py"""
import csv
import glob
import os
import shutil
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
os.chdir(RAIZ)
PARCIAL = Path("sueno_vigilia/corpus/parcial")
SALIDA = Path("sueno_vigilia/corpus/corpus_sv.csv")
COLS = ["paper_id", "titulo", "año", "enlace", "dominio", "nivel", "sv", "incluido", "incluido_a",
        "incluido_b", "motivo", "dimensiones", "piezas", "ubicacion", "grupo", "pdf_local"]
# Obligatorios: entregados por el usuario o ya calibrados. paper_id -> nota
OBLIGATORIOS = {"bazhenov2026src": "entregado por el usuario", "behrouz2026llmsleep": "entregado por el usuario"}
# paper_id -> (incluido_final, nota del orquestador)
DECISIONES: dict[str, tuple[str, str]] = {}
# identificadores distintos para el mismo paper (mismo arXiv): alias -> paper_id canónico
ALIAS = {"notjustone2026": "bazhenov2026src",
         "amerini2024wscl": "sorrenti2023wscl", "sorrenti2024wsc": "sorrenti2023wscl",  # arXiv 2401.08623
         "balogh2026neurons": "balogh2026wakesleep",  # 2603.25975
         "ha2018world": "ha2018worldmodels",  # 1803.10122
         "hafner2020dreamer": "hafner2020dreamerv1",  # 1912.01603
         "hafner2023dreamerv3": "hafner2025dreamerv3",  # 2301.04104 (id del corpus general)
         "kaiser2019simple": "kaiser2020simple",  # 1903.00374
         "kubo2025ep": "kubo2025eqprop",  # 2508.14081
         "micheli2022iris": "micheli2023iris",  # 2209.00588
         "smith2023decompiling": "palmarini2024decompiler",  # 2306.07856, primer autor Palmarini
         "tadros2022multsleep": "robinson2022sleep",
         "deperrois2022pad": "deperrois2022dreaming",  # 2109.04261  # 2209.05245, primer autor Robinson
         }
RANGO = {"sí": 4, "figura": 3, "sin_comparacion": 2, "dudoso": 1}


def mover_pdfs():
    Path("papers").mkdir(exist_ok=True)
    for f in glob.glob("sueno_vigilia/**/*.pdf", recursive=True) + glob.glob("sueno_vigilia/corpus/parcial/*.txt"):
        dest = Path("papers") / Path(f).name
        if not dest.exists():
            shutil.move(f, dest)
        else:
            os.remove(f)


def rango(r):
    return (RANGO.get(r.get("incluido", ""), 0), bool(r.get("ubicacion", "").strip()))


def main():
    mover_pdfs()
    filas = {}
    for f in sorted(PARCIAL.glob("*.csv")):
        grupo = f.stem
        for r in csv.DictReader(open(f, encoding="utf-8")):
            pid = (r.get("paper_id") or "").strip()
            pid = ALIAS.get(pid, pid)
            if not pid:
                continue
            r["grupo"] = grupo
            if pid in filas:
                viejo = filas[pid]
                otros = sorted({viejo["grupo"], grupo})
                if rango(r) > rango(viejo):
                    filas[pid] = r
                filas[pid]["grupo"] = ";".join(otros)
            else:
                filas[pid] = r
    out = []
    for pid, r in sorted(filas.items()):
        inc, mot = r.get("incluido", ""), r.get("motivo", "")
        if pid in OBLIGATORIOS and inc not in ("sí", "figura"):
            mot = f"{mot} || orquestador: obligatorio ({OBLIGATORIOS[pid]})"
            inc = "sí" if r.get("sv") in ("sí", "frontera") else inc
        if pid in DECISIONES:
            inc, nota = DECISIONES[pid]
            mot = f"{mot} || orquestador: {nota}"
        fila = {c: r.get(c, "") for c in COLS}
        fila.update(paper_id=pid, incluido=inc, motivo=mot)
        pdf = Path(f"papers/{pid}.pdf")
        fila["pdf_local"] = "sí" if pdf.exists() and pdf.stat().st_size > 50000 else "no"
        out.append(fila)
    with open(SALIDA, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        w.writeheader()
        w.writerows(out)
    # logs
    log = Path("logs/busquedas.md").read_text(encoding="utf-8")
    nuevos = []
    for f in sorted(PARCIAL.glob("*_log.md")):
        marca = f"<!-- sueno_vigilia · fase 1 · {f.stem} -->"
        if marca in log:
            continue
        filas_log = [ln for ln in f.read_text(encoding="utf-8").splitlines() if ln.startswith("| 20")]
        nuevos.append("\n" + marca + "\n" + "\n".join(filas_log))
    if nuevos:
        with open("logs/busquedas.md", "a", encoding="utf-8") as f:
            f.write("\n".join(nuevos) + "\n")
    print("filas:", len(out))
    print("incluido:", dict(Counter(r["incluido"] for r in out)))
    print("sv:", dict(Counter(r["sv"] for r in out)))
    print("nivel (incluidos):", dict(Counter(r["nivel"] for r in out if r["incluido"] in ("sí", "figura"))))
    print("dominio (incluidos):", dict(Counter(r["dominio"] for r in out if r["incluido"] in ("sí", "figura"))))
    print("incluidos sin PDF local:", [r["paper_id"] for r in out
                                        if r["incluido"] in ("sí", "figura") and r["pdf_local"] == "no"])


if __name__ == "__main__":
    main()
