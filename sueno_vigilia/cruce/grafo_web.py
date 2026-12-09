"""Genera sueno_vigilia/cruce/grafo.html: el mapa interactivo de la Tarea B (sueño-vigilia).
Determinista, sin LLM. Usa construir_b.py (mismas reglas, rubrica_sv.md B5) y la plantilla grafo_plantilla.html.
Uso (desde la raíz): python3 sueno_vigilia/cruce/grafo_web.py  y abrir sueno_vigilia/cruce/grafo.html."""
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import construir_b as B  # noqa: E402

DIMS = [
    ("D0", "Hay sueño", ["no", "sí"], "Si el algoritmo tiene fase de sueño. Apagarla es la ablación más básica."),
    ("D1", "Fuente", ["generada", "real_guardada", "ruido", "mezcla"],
     "De dónde sale lo soñado: muestras de un modelo, datos reales guardados, ruido o una mezcla."),
    ("D2", "Ancla", ["libre", "condicionado", "anclado_real", "estadistico", "mezcla"],
     "Desde dónde parte cada sueño generado: el prior, una etiqueta, un ejemplo real o una estadística de los datos."),
    ("D3", "Función del aprendiz", ["percibir", "actuar", "recordar", "incorporar", "generar", "anticipar"],
     "Para qué se entrena con el sueño: inferir causas, decidir, no olvidar, fijar lo nuevo, mejorar el generador o prepararse para lo que viene."),
    ("D4", "Señal", ["causa_conocida", "busqueda_verificada", "critico", "recompensa_tarea", "maestro",
                     "autosupervisada", "regla_local", "etiqueta_real"],
     "Contra qué se compara lo que produce el aprendiz sobre el sueño."),
    ("D5", "Reestructuración", ["no", "refactoriza", "comprime", "memoriza", "expande", "poda"],
     "Si el modelo cambia de estructura en el ciclo de sueño, no solo de pesos."),
    ("D6.longitud", "Longitud", ["un_paso", "secuencia"], "Si cada sueño es una muestra o un despliegue en el tiempo."),
    ("D6.cierre", "Cierre", ["truncado", "valor_aprendido"],
     "Si un valor aprendido estima lo que viene después del horizonte soñado."),
    ("D7", "Curación", ["ninguna", "filtro"], "Si se filtran los sueños antes de entrenar."),
]
CORTO = {"D6.longitud": "D6a", "D6.cierre": "D6b"}
DOMINIOS = ["rl", "composicional", "percepcion", "continuo", "lenguaje", "mixto"]


def usos_por_valor(papers):
    usos = {}
    for d in papers:
        for v in d.get("sv", {}).get("variantes", []):
            if v.get("D0") == "sí":
                usos.setdefault("D0|sí", []).append({"paper_id": d["paper_id"], "variante": v.get("id"), "sueno": ""})
            elif v.get("D0") == "no":
                usos.setdefault("D0|no", []).append({"paper_id": d["paper_id"], "variante": v.get("id"), "sueno": ""})
            d5 = B.norm_valor("D5", (v.get("D5") or {}).get("valor", ""))
            if d5 not in ("?", "na", ""):
                usos.setdefault(f"D5|{d5}", []).append({"paper_id": d["paper_id"], "variante": v.get("id"), "sueno": ""})
            for s in v.get("sueños", []):
                for dim in ("D1", "D2", "D3", "D4", "D6.longitud", "D6.cierre", "D7"):
                    if dim.startswith("D6."):
                        crudo = (s.get("D6") or {}).get(dim.split(".")[1], "")
                    else:
                        crudo = s.get(dim, "")
                    valores = crudo if isinstance(crudo, list) else str(crudo).split(";")
                    for x in valores:
                        val = B.norm_valor(dim, x)
                        if val in ("?", "na", ""):
                            continue
                        usos.setdefault(f"{dim}|{val}", []).append(
                            {"paper_id": d["paper_id"], "variante": v.get("id"), "sueno": s.get("nombre", "")})
    # un uso por (paper, variante, sueño) y valor
    for k, lst in usos.items():
        vistos, unicos = set(), []
        for u in lst:
            t = (u["paper_id"], u["variante"], u["sueno"])
            if t not in vistos:
                vistos.add(t)
                unicos.append(u)
        usos[k] = unicos
    return usos


def main():
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()):
        aristas = B.construir()
    papers = B.cargar()
    import csv
    series = list(csv.DictReader(open(AQUI / "series.csv", encoding="utf-8"))) if (AQUI / "series.csv").stat().st_size else []
    sin_dim = list(csv.DictReader(open(AQUI / "sin_dimension.csv", encoding="utf-8"))) if (AQUI / "sin_dimension.csv").stat().st_size else []
    datos = {
        "dims": [{"id": i, "corto": CORTO.get(i, i), "nombre": n, "valores": vals, "def": df} for i, n, vals, df in DIMS],
        "aristas": aristas,
        "usos": usos_por_valor(papers),
        "papers": {d["paper_id"]: {"titulo": d.get("titulo", ""), "enlace": d.get("enlace", "")} for d in papers},
        "n_papers": sum(bool(d.get("sv", {}).get("cmo")) for d in papers),
        "dominios": DOMINIOS, "series": series, "sin_dim": sin_dim,
    }
    html = (AQUI / "grafo_plantilla.html").read_text(encoding="utf-8").replace(
        "/*DATOS*/null", json.dumps(datos, ensure_ascii=False))
    html = html.replace("/*ESTILO_VISOR*/", (AQUI.parents[1] / "hipercubo" / "visor.css").read_text(encoding="utf-8"))
    html = html.replace("/*FLECHAS_VISOR*/", (AQUI.parents[1] / "hipercubo" / "flechas.js").read_text(encoding="utf-8"))
    (AQUI / "grafo.html").write_text(html, encoding="utf-8")
    n_arcos = sum(len(v) * (len(v) - 1) // 2 for _, _, v, _ in DIMS)
    obs = [k for k in aristas if any(k == f"{i}: {' — '.join(sorted([a, b]))}" for i, _, v, _ in DIMS
                                     for x, a in enumerate(v) for b in v[x + 1:])]
    rev = sum(any(c["rol"] == "limpio" for c in aristas[k]) for k in obs)
    print(f"arcos posibles: {n_arcos} · con comparaciones: {len(obs)} (revisados {rev}) · "
          f"con valores «?»: {len(aristas) - len(obs)}")


if __name__ == "__main__":
    main()
