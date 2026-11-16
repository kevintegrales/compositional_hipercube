"""Genera hipercubo/grafo.html: grafo interactivo de las 192 aristas del hipercubo {0,1}^6.

Determinista, sin LLM. Lee hipercubo/contrastes.csv, hipercubo/vertices_cobertura.csv y extraccion/*.json.
Uso (desde la raíz):  python3 hipercubo/grafo_web.py   y abrir hipercubo/grafo.html en el navegador.

Clasificación de cada arista (reglas de rubrica/rubrica.md, «Reglas del cruce»):
  revisada    al menos un contraste limpio (eje piezas, distancia exacta 1, establecido)
  dudosa      sin limpios, pero algún contraste de piezas puede caer en ella:
              distancia exacta 1 con certeza «sugerido», o «posible arista» (con «?»)
              cuya resolución de los «?» da esa arista
  no revisada ningún contraste
"""

import csv
import glob
import json
from itertools import product
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PIEZAS = ["Capacidad", "Geometría", "Pérdida", "Modos", "Redondeo", "Identidad"]
# Resumen de una línea de la regla «Bit = 1» de cada pieza (texto completo en rubrica/rubrica.md)
DEF_PIEZAS = [
    "límite de información explícito y deliberado: pocos bits por unidad (p. ej., código de K valores con log₂ K ≤ 16)",
    "la red siguiente recibe el locus en la base de indicadores (one-hot, o índice a una tabla de embeddings propia)",
    "la predicción del locus se entrena con entropía cruzada sobre clases o bins (CE, two-hot, HL-Gauss, KL categórica)",
    "el predictor entrega una categórica o mezcla y el sistema conserva más de una alternativa (muestrea, ramifica)",
    "en el rollout el valor del locus se reemplaza por un estado válido de un conjunto finito y ese valor se propaga",
    "el algoritmo usa igualdad exacta entre valores del locus (tablas, conteo, enumeración, deduplicación, verificación)",
]

# Locus con más contrastes de piezas; el resto se agrupa en «otros»
LOCUS_PRINCIPALES = ["estado", "objetivo", "tokens_imagen", "tokens_entrada", "accion"]


def grupo(locus):
    return locus if locus in LOCUS_PRINCIPALES else "otros"


def resoluciones(bits):
    return ["".join(v) for v in product(*[("0", "1") if c == "?" else (c,) for c in bits])]


def main():
    papers = {}
    for ruta in glob.glob(str(RAIZ / "extraccion" / "*.json")):
        d = json.load(open(ruta, encoding="utf-8"))
        papers[d["paper_id"]] = {"titulo": d.get("titulo", ""), "enlace": d.get("enlace", "")}

    aristas = {}  # "u-v" -> lista de contrastes
    for x in csv.DictReader(open(RAIZ / "hipercubo" / "contrastes.csv", encoding="utf-8")):
        if x["eje"] != "piezas" or x["dist_min"] not in ("0", "1") or int(x["dist_max"]) < 1:
            continue
        candidatas = set()
        for a in resoluciones(x["bits_a"]):
            for b in resoluciones(x["bits_b"]):
                if sum(p != q for p, q in zip(a, b)) == 1:
                    candidatas.add("-".join(sorted((a, b))))
        tipo = "limpia" if x["limpia"] == "sí" else "dudosa"
        info = {k: x[k] for k in ("paper_id", "comparacion_id", "locus", "bits_a", "bits_b", "certeza",
                                  "resultado", "metrica", "valor_a", "valor_b", "tarea",
                                  "ubicacion", "confusores", "contexto_a", "contexto_b")}
        info["tipo"] = tipo
        info["grupo"] = grupo(x["locus"])
        info["n_candidatas"] = len(candidatas)
        for e in candidatas:
            aristas.setdefault(e, []).append(info)

    vertices = {}
    for f in csv.DictReader(open(RAIZ / "hipercubo" / "vertices_cobertura.csv", encoding="utf-8")):
        vertices[f["bits"]] = {"evidencia": f["evidencia"], "firmes": int(f["n_condiciones_firmes"]),
                               "ambiguas": int(f["n_condiciones_ambiguas"]),
                               "papers": [x for x in f["papers"].split(";") if x]}
    # evidencia de vértices por grupo de locus (mismas reglas que construir.py, filtrando por locus)
    vlocus = {}
    for f in csv.DictReader(open(RAIZ / "hipercubo" / "condiciones.csv", encoding="utf-8")):
        g = grupo(f["locus"])
        for v in f["vertices"].split(";"):
            d = vlocus.setdefault(g, {}).setdefault(v, {"firmes": 0, "ambiguas": 0, "papers": set()})
            d["ambiguas" if f["ambigua"] == "sí" else "firmes"] += 1
            d["papers"].add(f["paper_id"])
    for g in vlocus.values():
        for d in g.values():
            d["evidencia"] = "firme" if d["firmes"] else "ambigua"
            d["papers"] = sorted(d["papers"])
    datos = {"piezas": PIEZAS, "def_piezas": DEF_PIEZAS, "papers": papers, "aristas": aristas,
             "vertices": vertices, "vlocus": vlocus, "grupos": LOCUS_PRINCIPALES + ["otros"]}
    plantilla = (RAIZ / "hipercubo" / "grafo_plantilla.html").read_text(encoding="utf-8")
    html = plantilla.replace("/*DATOS*/null", json.dumps(datos, ensure_ascii=False))
    (RAIZ / "hipercubo" / "grafo.html").write_text(html, encoding="utf-8")
    n_rev = sum(any(c["tipo"] == "limpia" for c in v) for v in aristas.values())
    print(f"aristas revisadas: {n_rev} · dudosas: {len(aristas) - n_rev} · "
          f"no revisadas: {192 - len(aristas)}")


if __name__ == "__main__":
    main()
