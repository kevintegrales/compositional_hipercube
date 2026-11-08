"""Prepara la Fase 5 (verificación). Determinista, sin modelos de lenguaje.

1. Recorre las comparaciones con cifras (solo_figura = false) de extraccion/*.json y selecciona las
   que alguna ficha/informe cita (alguna cifra de la comparación aparece en el texto de fichas/*.md
   o de informe.md). Escribe verificacion/afirmaciones/<paper_id>.json con lo que debe comprobarse.
2. Lista en verificacion/no_rastreables.csv las cifras de fichas/informe que no aparecen en ninguna
   extracción (pueden ser diferencias calculadas, cifras del capítulo, o errores).
Uso: python3 verificacion/preparar.py
"""
import csv, glob, json, re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
NUM = re.compile(r"(?<![\w.])\d+(?:[.,]\d+)?")


def normalizar(t):
    return t.replace(",", ".")


def tokens(texto, minimo_decimal=True):
    # quitar ids de arXiv, strings de bits, ids de comparación/condición
    texto = re.sub(r"\b\d{4}\.\d{4,5}\b", " ", texto)
    texto = re.sub(r"\b[01?]{6}\b", " ", texto)
    texto = re.sub(r"\b[\w]+_[\w]+\b", " ", texto)
    texto = re.sub(r"(?<![\d\w])([.,])(\d)", r"0\1\2", texto)  # .09 -> 0.09
    out = set()
    for m in NUM.findall(texto):
        n = normalizar(m)
        if re.fullmatch(r"[01]+", n):  # cadenas de bits
            continue
        if "." in n or len(n) >= 3:
            out.add(n.rstrip("0").rstrip(".") if "." in n else n)
            out.add(n)
    return out


def main():
    textos = {}
    for f in sorted(glob.glob(str(RAIZ / "fichas" / "*.md"))) + [str(RAIZ / "informe.md")]:
        p = Path(f)
        if p.exists():
            textos[p.name] = p.read_text(encoding="utf-8")
    citadas = set()
    for t in textos.values():
        citadas |= tokens(t)
    todas_extraccion = set()
    n_comp = 0
    por_paper = {}
    for f in sorted(glob.glob(str(RAIZ / "extraccion" / "*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        conds = {c["id"]: c for c in d["condiciones"]}
        claims = []
        for x in d["comparaciones"]:
            blob = " ".join(str(x.get(k, "")) for k in ("valor_a", "valor_b", "magnitud", "nota", "metrica", "contexto_a", "contexto_b"))
            todas_extraccion |= tokens(blob)
            if x["solo_figura"] is True:
                continue
            tv = tokens(f"{x['valor_a']} {x['valor_b']}")
            if not tv:
                continue
            if tv & citadas:
                claims.append({
                    "afirmacion_id": x["id"],
                    "tarea": x["tarea"],
                    "metrica": x["metrica"],
                    "condicion_a": conds[x["a"]]["descripcion"][:260],
                    "valor_a": x["valor_a"],
                    "condicion_b": conds[x["b"]]["descripcion"][:260],
                    "valor_b": x["valor_b"],
                    "contexto_a": x.get("contexto_a", ""),
                    "contexto_b": x.get("contexto_b", ""),
                    "ubicacion": x["ubicacion"],
                })
        n_comp += len(claims)
        if claims:
            por_paper[d["paper_id"]] = {"paper_id": d["paper_id"], "enlace": d["enlace"], "afirmaciones": claims}
    for viejo in (RAIZ / "verificacion" / "afirmaciones").glob("*.json"):
        viejo.unlink()
    for pid, obj in por_paper.items():
        with open(RAIZ / "verificacion" / "afirmaciones" / f"{pid}.json", "w", encoding="utf-8") as f:
            json.dump(obj, f, ensure_ascii=False, indent=2)
    # cifras de fichas/informe sin rastro en ninguna extracción
    filas = []
    for nombre, t in sorted(textos.items()):
        sin = sorted(tokens(t) - todas_extraccion - {x.rstrip("0").rstrip(".") for x in todas_extraccion if "." in x})
        for tok in sin:
            ctx = next((l.strip() for l in t.splitlines() if re.search(rf"(?<![\w.]){re.escape(tok).replace(chr(46), '[.,]')}", l)), "")
            filas.append({"documento": nombre, "cifra": tok, "contexto": ctx[:300]})
    with open(RAIZ / "verificacion" / "no_rastreables.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["documento", "cifra", "contexto"])
        w.writeheader()
        w.writerows(filas)
    print(f"papers con afirmaciones: {len(por_paper)} · comparaciones a verificar: {n_comp} · cifras no rastreables: {len(filas)} en {len({r['documento'] for r in filas})} documentos")


if __name__ == "__main__":
    main()
