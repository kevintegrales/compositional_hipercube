"""Construye el hipercubo a partir de extraccion/*.json. Determinista, sin modelos de lenguaje.

Las reglas de criterio están en rubrica/rubrica.md, sección «Reglas del cruce (Fase 3)».
Uso (desde la raíz del repo):  python3 hipercubo/construir.py
  Opciones: --entradas DIR [DIR ...]  carpetas con <paper_id>.json (por defecto: extraccion).
              Si un paper_id aparece en varias, prevalece la última carpeta.
            --salida DIR  carpeta de salida (por defecto: hipercubo).

Salidas en hipercubo/:
  condiciones.csv          cada condición observada y sus vértices compatibles
  contrastes.csv           cada comparación con distancia, bits que cambian y si es ablación limpia
  vertices_cobertura.csv   los 64 vértices con su evidencia (insumo para las fichas de la Fase 4)
  cobertura.png            figura del hipercubo
"""

import argparse
import csv
import glob
import json
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "hipercubo"
PIEZAS = ["Capacidad", "Geometría", "Pérdida", "Modos", "Redondeo", "Identidad"]
TODOS = ["".join(b) for b in product("01", repeat=6)]


def compatibles(bits):
    """Vértices que se obtienen reemplazando cada '?' por 0 y 1 (regla 1)."""
    opciones = [("0", "1") if c == "?" else (c,) for c in bits]
    return ["".join(v) for v in product(*opciones)]


def distancias(a, b):
    """Distancia mínima y máxima sobre todas las resoluciones de los '?' (regla 2)."""
    dmin = dmax = 0
    for x, y in zip(a, b):
        if x == "?" or y == "?":
            dmax += 1
        elif x != y:
            dmin += 1
            dmax += 1
    return dmin, dmax


ENTRADAS = [RAIZ / "extraccion"]


def cargar():
    por_id = {}
    for carpeta in ENTRADAS:
        for ruta in sorted(glob.glob(str(Path(carpeta) / "*.json"))):
            with open(ruta, encoding="utf-8") as f:
                d = json.load(f)
            por_id[d["paper_id"]] = d
    return [por_id[k] for k in sorted(por_id)]


def construir():
    papers = cargar()
    filas_cond, filas_contr = [], []
    firmes = defaultdict(set)      # vértice -> condiciones sin '?'
    ambiguas = defaultdict(set)    # vértice -> condiciones con '?'
    papers_vertice = defaultdict(set)
    aristas = defaultdict(list)    # (u, v) -> ids de contrastes limpios
    posibles = defaultdict(list)

    for d in papers:
        pid = d["paper_id"]
        conds = {c["id"]: c for c in d["condiciones"]}
        for c in d["condiciones"]:
            vs = compatibles(c["bits"])
            amb = "?" in c["bits"]
            for v in vs:
                (ambiguas if amb else firmes)[v].add(c["id"])
                papers_vertice[v].add(pid)
            filas_cond.append({
                "paper_id": pid, "condicion_id": c["id"], "locus": c["locus"],
                "bits": c["bits"], "ambigua": "sí" if amb else "no",
                "n_vertices": len(vs), "vertices": ";".join(vs),
                "descripcion": c["descripcion"],
            })
        for x in d["comparaciones"]:
            a, b = conds[x["a"]]["bits"], conds[x["b"]]["bits"]
            dmin, dmax = distancias(a, b)
            exacta = dmin == dmax
            cambian = [str(i + 1) for i, (p, q) in enumerate(zip(a, b)) if "?" not in (p, q) and p != q]
            inciertos = [str(i + 1) for i, (p, q) in enumerate(zip(a, b)) if "?" in (p, q)]
            es_piezas = x["eje"] == "piezas"
            limpia = es_piezas and exacta and dmin == 1 and x["certeza"] == "establecido"
            posible = es_piezas and not limpia and dmin <= 1 <= dmax
            arista = ""
            if es_piezas and exacta and dmin == 1:
                u, v = sorted((a, b))
                arista = f"{u}-{v}"
                if limpia:
                    aristas[(u, v)].append(x["id"])
            if posible:
                posibles[cambian[0] if cambian else "?"].append(x["id"])
            filas_contr.append({
                "paper_id": pid, "comparacion_id": x["id"], "eje": x["eje"],
                "locus": conds[x["a"]]["locus"], "a": x["a"], "b": x["b"],
                "bits_a": a, "bits_b": b, "dist_min": dmin, "dist_max": dmax,
                "dist_exacta": "sí" if exacta else "no",
                "bits_cambian": ";".join(cambian), "bits_inciertos": ";".join(inciertos),
                "limpia": "sí" if limpia else "no",
                "posible_arista": "sí" if posible else "no",
                "solo_confusores": "sí" if es_piezas and exacta and dmin == 0 else "no",
                "arista": arista, "certeza": x["certeza"], "resultado": x["resultado"],
                "metrica": x["metrica"], "valor_a": x["valor_a"], "valor_b": x["valor_b"],
                "tarea": x["tarea"], "ubicacion": x["ubicacion"],
                "solo_figura": "sí" if x["solo_figura"] else "no",
                "confusores": " | ".join(x.get("confusores", [])),
                "contexto_a": x.get("contexto_a", ""), "contexto_b": x.get("contexto_b", ""),
            })

    # cobertura por vértice
    filas_vert = []
    for v in TODOS:
        inc = [f"{u}-{w}" for (u, w) in sorted(aristas) if v in (u, w)]
        filas_vert.append({
            "bits": v, "n_activas": v.count("1"),
            "evidencia": "firme" if firmes[v] else ("ambigua" if ambiguas[v] else "ninguna"),
            "n_condiciones_firmes": len(firmes[v]), "n_condiciones_ambiguas": len(ambiguas[v]),
            "papers": ";".join(sorted(papers_vertice[v])),
            "aristas_limpias": ";".join(inc),
        })

    escribir(SALIDA / "condiciones.csv", filas_cond)
    escribir(SALIDA / "contrastes.csv", filas_contr)
    escribir(SALIDA / "vertices_cobertura.csv", filas_vert)
    figura(filas_vert, aristas, filas_contr)
    resumen(papers, filas_cond, filas_contr, filas_vert, aristas, posibles)


def escribir(ruta, filas):
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)


def pieza_de(u, v):
    return next(i for i in range(6) if u[i] != v[i])


def figura(filas_vert, aristas, filas_contr):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap
    from matplotlib.lines import Line2D

    azul, naranjo = "#2f6fb5", "#e8772e"  # convenciones del capítulo
    cmap = LinearSegmentedColormap.from_list("cont_disc", [azul, naranjo])
    colores_pieza = ["#1b9e77", "#7570b3", "#d95f02", "#e7298a", "#66a61e", "#a6761d"]

    capas = defaultdict(list)
    for v in TODOS:
        capas[v.count("1")].append(v)
    pos = {}
    for w, vs in capas.items():
        n = len(vs)
        for i, v in enumerate(sorted(vs, reverse=True)):
            pos[v] = ((i - (n - 1) / 2) * 1.0, w * 2.2)

    fig, (ax, axb) = plt.subplots(1, 2, figsize=(22, 12.5), gridspec_kw={"width_ratios": [3.2, 1]})
    for u in TODOS:
        for i in range(6):
            if u[i] == "0":
                v = u[:i] + "1" + u[i + 1:]
                (x1, y1), (x2, y2) = pos[u], pos[v]
                ax.plot([x1, x2], [y1, y2], color="#d0d0d0", lw=0.4, zorder=1)
    for (u, v), ids in sorted(aristas.items()):
        (x1, y1), (x2, y2) = pos[u], pos[v]
        ax.plot([x1, x2], [y1, y2], color=colores_pieza[pieza_de(u, v)],
                lw=1.8 + 1.2 * min(len(ids), 5), zorder=2, solid_capstyle="round")
    estado = {f["bits"]: f["evidencia"] for f in filas_vert}
    for v in TODOS:
        x, y = pos[v]
        c = cmap(v.count("1") / 6)
        if estado[v] == "firme":
            ax.scatter(x, y, s=520, color=c, edgecolor="black", lw=1.2, zorder=3)
        elif estado[v] == "ambigua":
            ax.scatter(x, y, s=520, color=c, alpha=0.35, edgecolor=c, lw=1.5, zorder=3, hatch="///")
        else:
            ax.scatter(x, y, s=520, color="white", edgecolor=c, lw=1.5, zorder=3)
        ax.text(x, y - 0.62, v, ha="center", va="top", fontsize=7.5, family="monospace", zorder=4)
    for w in range(7):
        ax.text(-10.8, w * 2.2, f"{w} piezas\nactivas", ha="left", va="center", fontsize=9, color="#555")
    ax.set_xlim(-11, 10.5)
    ax.set_ylim(-1.2, 14.2)
    ax.axis("off")
    ax.set_title("Hipercubo {0,1}⁶: vértices con condiciones observadas y aristas con ablaciones limpias\n"
                 "(orden de bits: 1 Capacidad · 2 Geometría · 3 Pérdida · 4 Modos · 5 Redondeo · 6 Identidad)",
                 fontsize=12)
    leyenda = [
        Line2D([], [], marker="o", ls="", ms=13, mfc=azul, mec="black", label="evidencia firme (continuo → azul)"),
        Line2D([], [], marker="o", ls="", ms=13, mfc=naranjo, mec="black", label="evidencia firme (discreto → naranjo)"),
        Line2D([], [], marker="o", ls="", ms=13, mfc=cmap(0.5), alpha=0.35, mec=cmap(0.5), label="solo condiciones con «?»"),
        Line2D([], [], marker="o", ls="", ms=13, mfc="white", mec="grey", label="sin evidencia"),
    ] + [Line2D([], [], color=colores_pieza[i], lw=4, label=f"ablación limpia: pieza {i+1} {PIEZAS[i]}")
         for i in range(6)]
    ax.legend(handles=leyenda, loc="upper center", bbox_to_anchor=(0.5, -0.01), ncol=3, fontsize=9, frameon=False)

    # panel derecho: contrastes limpios y posibles por pieza
    limpios = Counter()
    posibles = Counter()
    for f in filas_contr:
        if f["limpia"] == "sí":
            limpios[int(f["bits_cambian"]) - 1] += 1
        elif f["posible_arista"] == "sí" and f["bits_cambian"]:
            posibles[int(f["bits_cambian"].split(";")[0]) - 1] += 1
    aristas_pieza = Counter(pieza_de(u, v) for (u, v) in aristas)
    ys = list(range(6))[::-1]
    axb.barh([y + 0.2 for y in ys], [limpios[i] for i in range(6)], height=0.4,
             color=colores_pieza, label="contrastes limpios")
    axb.barh([y - 0.2 for y in ys], [posibles[i] for i in range(6)], height=0.4,
             color=colores_pieza, alpha=0.35, label="posibles (con «?»)")
    for i, y in zip(range(6), ys):
        axb.text(max(limpios[i], posibles[i]) + 0.5, y, f"{aristas_pieza[i]} arista" + ("" if aristas_pieza[i] == 1 else "s"), va="center", fontsize=9)
    axb.set_yticks(ys)
    axb.set_yticklabels([f"{i+1} {PIEZAS[i]}" for i in range(6)])
    axb.set_xlabel("número de contrastes")
    axb.set_title("Ablaciones por pieza", fontsize=12)
    axb.legend(loc="lower right", fontsize=9, frameon=False)
    axb.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(SALIDA / "cobertura.png", dpi=130)
    plt.close(fig)


def resumen(papers, filas_cond, filas_contr, filas_vert, aristas, posibles):
    ev = Counter(f["evidencia"] for f in filas_vert)
    ejes = Counter(f["eje"] for f in filas_contr)
    limpios = Counter(int(f["bits_cambian"]) for f in filas_contr if f["limpia"] == "sí")
    aristas_pieza = Counter(pieza_de(u, v) + 1 for (u, v) in aristas)
    print(f"Papers: {len(papers)} · condiciones: {len(filas_cond)} "
          f"({sum(f['ambigua'] == 'sí' for f in filas_cond)} ambiguas) · comparaciones: {len(filas_contr)}")
    print(f"Comparaciones por eje: {dict(ejes)}")
    print(f"Vértices: {ev['firme']} con evidencia firme, {ev['ambigua']} solo ambigua, "
          f"{ev['ninguna']} sin evidencia (de 64)")
    print("Vértices con evidencia firme:",
          " ".join(f["bits"] for f in filas_vert if f["evidencia"] == "firme"))
    print(f"Aristas con ablación limpia: {len(aristas)} de 192 · contrastes limpios: {sum(limpios.values())}")
    print(f"Contrastes de piezas con distancia 0 (solo confusores): "
          f"{sum(f['solo_confusores'] == 'sí' for f in filas_contr)}")
    print("Por pieza (contrastes limpios / aristas distintas / posibles con «?»):")
    for i in range(1, 7):
        print(f"  {i} {PIEZAS[i-1]:<10} {limpios[i]:>3} / {aristas_pieza[i]:>2} / {len(posibles.get(str(i), [])):>3}")
    peor = min(range(1, 7), key=lambda i: (aristas_pieza[i], limpios[i]))
    print(f"Pieza peor cubierta: {peor} {PIEZAS[peor-1]}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--entradas", nargs="+", default=None)
    ap.add_argument("--salida", default=None)
    args = ap.parse_args()
    if args.entradas:
        ENTRADAS = [Path(e) if Path(e).is_absolute() else RAIZ / e for e in args.entradas]
    if args.salida:
        SALIDA = Path(args.salida) if Path(args.salida).is_absolute() else RAIZ / args.salida
        SALIDA.mkdir(parents=True, exist_ok=True)
    construir()
