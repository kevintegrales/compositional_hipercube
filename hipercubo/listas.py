"""Genera dos listas (deterministas, sin modelos de lenguaje):
  hipercubo/combinaciones_por_paper.md : vértices que ocupa cada paper, a partir de condiciones.csv.
  rubrica/combinaciones_dudosas.md     : vértices que parecen imposibles de implementar, con la
                                         construcción que los hace posibles y la evidencia que tienen.
Uso: python3 hipercubo/listas.py   (después de hipercubo/construir.py)"""
import csv, json, glob
from collections import defaultdict
from pathlib import Path

R = Path(__file__).resolve().parent.parent
PI = ["Capacidad", "Geometría", "Pérdida", "Modos", "Redondeo", "Identidad"]
cond = list(csv.DictReader(open(R / "hipercubo/condiciones.csv", encoding="utf-8")))
vert = {r["bits"]: r for r in csv.DictReader(open(R / "rubrica/vertices.csv", encoding="utf-8"))}
cob = {r["bits"]: r for r in csv.DictReader(open(R / "hipercubo/vertices_cobertura.csv", encoding="utf-8"))}
titulos = {json.load(open(f, encoding="utf-8"))["paper_id"]: json.load(open(f, encoding="utf-8"))["titulo"]
           for f in glob.glob(str(R / "extraccion/*.json"))}
corpus = {r["paper_id"]: r for r in csv.DictReader(open(R / "corpus/corpus.csv", encoding="utf-8"))}

# ---------- 1. por paper ----------
por = defaultdict(list)
for c in cond:
    por[c["paper_id"]].append(c)
L = ["# Combinaciones por paper", "",
     "Generado por `hipercubo/listas.py` desde `hipercubo/condiciones.csv`. Bits en orden "
     "1 Capacidad · 2 Geometría · 3 Pérdida · 4 Modos · 5 Redondeo · 6 Identidad. "
     "«?» = el paper no permite decidir ese bit. Entre paréntesis, cuántas condiciones del paper caen en ese vector.", ""]
L += ["| Paper | Dominio | Locus | Vectores firmes | Vectores con «?» |", "|---|---|---|---|---|"]
for pid in sorted(por):
    cs = por[pid]
    def agrupa(lista):
        cnt = defaultdict(int)
        for c in lista:
            cnt[c["bits"]] += 1
        return ", ".join(f"`{b}`" + (f" ({n})" if n > 1 else "") for b, n in sorted(cnt.items()))
    firmes = agrupa([c for c in cs if c["ambigua"] == "no"]) or "—"
    amb = agrupa([c for c in cs if c["ambigua"] == "sí"]) or "—"
    loci = ", ".join(sorted({c["locus"] for c in cs}))
    dom = corpus.get(pid, {}).get("dominio", "")
    L.append(f"| **{pid}** — {titulos.get(pid, '')[:70]} | {dom} | {loci} | {firmes} | {amb} |")
L += ["", f"Total: {len(por)} papers, {len(cond)} condiciones "
      f"({sum(c['ambigua'] == 'sí' for c in cond)} con «?»)."]
(R / "hipercubo/combinaciones_por_paper.md").write_text("\n".join(L) + "\n", encoding="utf-8")

# ---------- 2. combinaciones que parecen imposibles ----------
def grupo(b):
    c, g, l, m, r, i = (x == "1" for x in b)
    gs = []
    if g and not r:
        gs.append("A")
    if i and not r:
        gs.append("B")
    if r and not c:
        gs.append("C")
    return gs

GRUPOS = {
    "A": ("One-hot sin códigos (geometría 1, redondeo 0)",
          "¿Cómo se entrega un one-hot si nunca se elige un código?",
          "One-hot blando: se entrega el vector de probabilidades sobre K códigos sin elegir vértice "
          "(softmax o Gumbel-softmax a temperatura alta, capa de prototipos, SimNorm)."),
    "B": ("Identidad exacta sin redondeo (identidad 1, redondeo 0)",
          "¿Cómo se compara por igualdad exacta un estado continuo?",
          "Se compara una clave discreta auxiliar (hash, celda) mientras el estado que se propaga sigue continuo "
          "(conteo con SimHash, archivo de celdas de Go-Explore)."),
    "C": ("Redondeo sin cuello de botella (redondeo 1, capacidad 0)",
          "¿Cómo se redondea a un conjunto finito sin limitar los bits?",
          "Retícula no acotada o muy fina (redondear a enteros sin acotar con tanh): hay margen, pero no límite de bits."),
}
ev = lambda b: cob[b]["evidencia"]
D = ["# Combinaciones que parecen imposibles de implementar", "",
     "Generado por `hipercubo/listas.py`. Con la **lectura amplia** de la rúbrica (la aprobada en la Fase 0) "
     "ninguna de las 64 combinaciones es imposible: todas tienen al menos una construcción. Pero hay tres "
     "familias que a primera vista parecen contradictorias, y con la **lectura estricta** (exigir códigos duros que "
     "se propagan para tener geometría one-hot o identidad exacta) las familias A y B pasarían a «no definido».", ""]
dud = [b for b in sorted(vert) if grupo(b)]
for k, (nombre, por_que, como) in GRUPOS.items():
    vs = [b for b in dud if k in grupo(b)]
    estr = " Con la lectura estricta: **no definido**." if k in "AB" else " Con la lectura estricta: sigue siendo factible."
    D += [f"## {k}. {nombre} — {len(vs)} vértices", "",
          f"**Por qué parece imposible.** {por_que}", "",
          f"**Cómo se construye.** {como}{estr}", "",
          "| Vértice | Piezas activas | Otras familias | Evidencia en el corpus |", "|---|---|---|---|"]
    for b in vs:
        otras = ", ".join(x for x in grupo(b) if x != k) or "—"
        firm = sorted({c["paper_id"] for c in cond if c["bits"] == b})
        amb = sorted({c["paper_id"] for c in cond if c["ambigua"] == "sí" and b in c["vertices"].split(";")})
        partes = []
        if firm:
            partes.append("firme: " + ", ".join(firm))
        if amb:
            partes.append(f"con «?»: {len(amb)} papers")
        D.append(f"| `{b}` | {vert[b]['piezas_activas']} | {otras} | {'; '.join(partes) or 'ninguna'} |")
    D.append("")
n_estr = sum(1 for b in dud if set(grupo(b)) & {"A", "B"})
D += ["## Resumen", "",
      f"- Vértices en alguna familia dudosa: **{len(dud)}** de 64 (A ∪ B ∪ C).",
      f"- No definidos con la lectura estricta (A ∪ B): **{n_estr}**.",
      f"- De los dudosos, con evidencia firme en el corpus: "
      f"{', '.join('`'+b+'`' for b in dud if ev(b) == 'firme') or 'ninguno'}; "
      f"solo ambigua: {sum(ev(b) == 'ambigua' for b in dud)}; sin evidencia: {sum(ev(b) == 'ninguna' for b in dud)}.",
      "- Que un vértice dudoso tenga evidencia firme muestra que la construcción no es solo teórica.", ""]
(R / "rubrica/combinaciones_dudosas.md").write_text("\n".join(D), encoding="utf-8")
print(f"{len(por)} papers listados; {len(dud)} vértices dudosos ({n_estr} no definidos en lectura estricta)")
