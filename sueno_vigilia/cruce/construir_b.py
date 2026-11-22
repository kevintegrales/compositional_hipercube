"""Cruce de la Tarea B (sueño-vigilia): aristas por dimensión, series y mapa de brechas.
Determinista, sin modelos de lenguaje. Reglas: sueno_vigilia/rubrica_sv.md, sección B5.
Uso (desde la raíz): python3 sueno_vigilia/cruce/construir_b.py

Lee sueno_vigilia/extraccion/*.json y escribe en sueno_vigilia/cruce/:
  cmo.csv            una fila por fila CMO, con la arista asignada (si la hay)
  aristas_b.csv      una fila por arista observada «Dk: x — y» con su estado y conteos
  mapa_contexto.csv  arista × rasgo de contexto (conteos por certeza y dirección)
  mapa_resultado.csv arista × tipo de resultado
  series.csv         filas CMO de H (D6), dosis/frecuencia (D8) y fidelidad
  sin_dimension.csv  cambios del sueño que no caben en ninguna dimensión
"""
import csv
import glob
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "sueno_vigilia"))
import validar as V  # noqa: E402  (valores permitidos de cada dimensión)

PERMITIDOS = {"D0": V.D0, "D1": V.D1, "D2": V.D2, "D3": V.D3, "D4": V.D4, "D5": V.D5,
              "D6.longitud": V.LONG, "D6.cierre": V.CIERRE, "D7": V.D7}
SALIDA = RAIZ / "sueno_vigilia" / "cruce"
CATEGORICAS = {"D0", "D1", "D2", "D3", "D4", "D5", "D6.longitud", "D6.cierre", "D7"}
SERIES = {"D6.H", "D8", "D8.dosis", "D8.frecuencia", "fidelidad"}
NOMBRES = {"D0": "Hay sueño", "D1": "Fuente", "D2": "Ancla", "D3": "Función del aprendiz",
           "D4": "Señal", "D5": "Reestructuración", "D6.longitud": "Longitud", "D6.cierre": "Cierre",
           "D7": "Curación", "D6.H": "Horizonte", "D8": "Dosis", "D8.dosis": "Dosis",
           "D8.frecuencia": "Frecuencia", "fidelidad": "Fidelidad"}
RASGOS = ["dominio", "presupuesto", "no_estacionario", "estocastico", "horizonte", "observacion"]
PATRON = re.compile(r"^\s*(D\d(?:\.\w+)?|fidelidad)(?:\[([^\]]*)\])?\s*:\s*(.*?)\s*(?:→|->)\s*(.*?)\s*$")


def parsear(m):
    """'D1: generada → real_guardada' -> (dim, sueño, x, y); None si no se reconoce.
    Acepta variantes de escritura de los extractores: 'D8 (serie): …', 'D6.H (serie): …', 'D8.dosis: …'."""
    m = re.sub(r"^\s*(D\d(?:\.\w+)?)\s*\(serie\)\s*:", r"\1:", str(m), flags=re.I)
    m = re.sub(r"^\s*D6\.h\b", "D6.H", m)
    r = PATRON.match(m)
    if not r:
        return None
    dim, sueno, x, y = r.groups()
    if dim == "D6":
        dim = "D6.longitud"
    return dim, sueno or "", x, y


def norm_valor(dim, v):
    """Reduce un valor escrito con texto libre al valor permitido que contiene; '?' si no hay ninguno."""
    v = str(v).strip()
    if dim not in PERMITIDOS:
        return v
    if v in PERMITIDOS[dim] or v in ("?", "na"):
        return v
    encontrados = [p for p in sorted(PERMITIDOS[dim], key=len, reverse=True)
                   if re.search(rf"(?<![\w]){re.escape(p)}(?![\w])", v)]
    return encontrados[0] if len(encontrados) == 1 else "?"


def valor_variante(var, dim, sueno):
    """Valor de una dimensión en una variante (para orientar a/b)."""
    if var is None:
        return None
    if dim == "D0":
        return var.get("D0")
    if dim == "D5":
        return (var.get("D5") or {}).get("valor")
    suenos = var.get("sueños") or []
    s = next((x for x in suenos if x.get("nombre") == sueno), suenos[0] if suenos else None)
    if s is None:
        return None
    if dim.startswith("D6."):
        return (s.get("D6") or {}).get(dim.split(".")[1])
    v = s.get(dim)
    return ";".join(v) if isinstance(v, list) else v


def cargar():
    papers = []
    for ruta in sorted(glob.glob(str(RAIZ / "sueno_vigilia" / "extraccion" / "*.json"))):
        papers.append(json.load(open(ruta, encoding="utf-8")))
    return papers


def construir():
    filas, series, sin_dim = [], [], []
    aristas = defaultdict(list)
    for d in cargar():
        pid = d["paper_id"]
        variantes = {v.get("id"): v for v in d.get("sv", {}).get("variantes", [])}
        for m in d.get("sv", {}).get("cmo", []):
            ctx = m.get("contexto") or {}
            base = {"paper_id": pid, "cmo_id": m["id"], "nivel": d.get("nivel", ""), "eje_b": m["eje_b"],
                    "tipo": m["tipo"], "certeza": m["certeza"], "direccion": m.get("direccion", ""),
                    "resultado_tipo": m.get("resultado_tipo", ""), "metrica": m.get("metrica", ""),
                    "valor_a": m.get("valor_a", ""), "valor_b": m.get("valor_b", ""), "a": m.get("a", ""),
                    "b": m.get("b", ""), "tarea": m.get("tarea", ""), "ubicacion": m.get("ubicacion", ""),
                    "solo_figura": "sí" if m.get("solo_figura") else "no",
                    "control_descrito": m.get("control_descrito", ""),
                    "confusores": " | ".join(m.get("confusores") or []),
                    "mecanismo": " | ".join(map(str, m.get("mecanismo") or [])),
                    "mecanismo_declarado": m.get("mecanismo_declarado", ""), "nota": m.get("nota", "")}
            base.update({f"ctx_{k}": ctx.get(k, "") for k in RASGOS + ["n_tareas"]})
            cambios = [parsear(x) for x in (m.get("mecanismo") or [])]
            cat = []
            for c in cambios:
                if not (c and c[0] in CATEGORICAS):
                    continue
                dim, sueno, x, y = c
                x, y = norm_valor(dim, x), norm_valor(dim, y)
                va = norm_valor(dim, valor_variante(variantes.get(m.get("a")), dim, sueno) or "")
                if va == y and va != x:  # el mecanismo venía escrito b → a
                    x, y = y, x
                if x == y:  # tras normalizar no cambia el valor: no es un arco (se lista como sin dimensión)
                    sin_dim.append({**base, "cambio": f"sin_dimension: {c[0]} sin cambio de valor tras normalizar ({c[2]} → {c[3]})"})
                    continue
                cat.append((dim, sueno, x, y))
            ser = [c for c in cambios if c and c[0] in SERIES]
            raros = [x for x, c in zip(m.get("mecanismo") or [], cambios)
                     if c is None or (c[0] not in CATEGORICAS and c[0] not in SERIES)]
            # dimensiones con '?' en algún lado
            incierta = any("?" in (c[2] + c[3]) for c in cat)
            fila = dict(base, arista="", rol_arista="", n_cambios=len(cat))
            if m["eje_b"] == "sueño" and m["tipo"] != "afirmacion":
                if cat:
                    # la arista es la de la primera dimensión categórica; si cambian varias, el
                    # contraste se asigna como «dudoso» a cada una (B5.1)
                    limpio = (len(cat) == 1 and not ser and m["certeza"] == "establecido" and not incierta)
                    for (dim, sueno, x, y) in cat:
                        vx, vy = sorted([x, y])
                        clave = f"{dim}: {vx} — {vy}"
                        aristas[clave].append({**base, "rol": "limpio" if limpio else "dudoso",
                                               "sueño": sueno, "x": x, "y": y})
                    fila["arista"] = " ; ".join(f"{c[0]}: {' — '.join(sorted([c[2], c[3]]))}" for c in cat)
                    fila["rol_arista"] = "limpio" if limpio else "dudoso"
                for (dim, sueno, x, y) in ser:
                    series.append({**base, "dimension": dim, "sueño": sueno, "x": x, "y": y})
                for r in raros:
                    sin_dim.append({**base, "cambio": r})
            filas.append(fila)
    escribir(SALIDA / "cmo.csv", filas)
    # aristas
    filas_ar = []
    for clave, cs in sorted(aristas.items()):
        dim = clave.split(":")[0]
        x, y = clave.split(": ", 1)[1].split(" — ")
        n_l = sum(c["rol"] == "limpio" for c in cs)
        a_favor = Counter()
        for c in cs:
            if c["direccion"] == "a mejor que b":
                ganador = c["x"]
            elif c["direccion"] == "b mejor que a":
                ganador = c["y"]
            else:
                ganador = "empate_o_mixto"
            # x es el valor de a y y el de b en el mecanismo
            a_favor[ganador] += 1
        filas_ar.append({"arista": clave, "dimension": dim, "nombre": NOMBRES.get(dim, dim), "x": x, "y": y,
                         "estado": "revisada" if n_l else "dudosa", "n_contrastes": len(cs), "n_limpios": n_l,
                         "n_solo_figura": sum(c["solo_figura"] == "sí" for c in cs),
                         "a_favor_x": a_favor[x], "a_favor_y": a_favor[y],
                         "empate_o_mixto": a_favor["empate_o_mixto"],
                         "papers": ";".join(sorted({c["paper_id"] for c in cs}))})
    escribir(SALIDA / "aristas_b.csv", filas_ar)
    # mapas de brechas
    mapa_c, mapa_r = [], []
    for clave, cs in sorted(aristas.items()):
        for rasgo in RASGOS:
            por_valor = defaultdict(list)
            for c in cs:
                por_valor[c[f"ctx_{rasgo}"] or "?"].append(c)
            for val, lst in sorted(por_valor.items()):
                mapa_c.append(celda(clave, rasgo, val, lst))
        por_res = defaultdict(list)
        for c in cs:
            por_res[c["resultado_tipo"] or "?"].append(c)
        for val, lst in sorted(por_res.items()):
            mapa_r.append(celda(clave, "resultado", val, lst))
    escribir(SALIDA / "mapa_contexto.csv", mapa_c)
    escribir(SALIDA / "mapa_resultado.csv", mapa_r)
    escribir(SALIDA / "series.csv", series)
    escribir(SALIDA / "sin_dimension.csv", sin_dim)
    resumen(filas, filas_ar, series, sin_dim)
    return aristas


def celda(clave, rasgo, val, lst):
    def gana(c):
        return c["x"] if c["direccion"] == "a mejor que b" else c["y"] if c["direccion"] == "b mejor que a" else "="
    x, y = clave.split(": ", 1)[1].split(" — ")
    g = Counter(gana(c) for c in lst)
    return {"arista": clave, "rasgo": rasgo, "valor": val, "n": len(lst),
            "establecido": sum(c["certeza"] == "establecido" for c in lst),
            "sugerido": sum(c["certeza"] == "sugerido" for c in lst),
            "solo_figura": sum(c["solo_figura"] == "sí" for c in lst),
            "gana_x": g[x], "gana_y": g[y], "empate_o_mixto": g["="]}


def escribir(ruta, filas):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    if not filas:
        ruta.write_text("", encoding="utf-8")
        return
    campos = list(dict.fromkeys(k for f in filas for k in f))
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        w.writerows(filas)


def resumen(filas, filas_ar, series, sin_dim):
    ejes = Counter(f["eje_b"] for f in filas)
    print(f"Filas CMO: {len(filas)} · por eje_b: {dict(ejes)}")
    print(f"Aristas observadas: {len(filas_ar)} · revisadas: {sum(a['estado'] == 'revisada' for a in filas_ar)}")
    por_dim = Counter(a["dimension"] for a in filas_ar)
    for dim in sorted(por_dim):
        print(f"  {dim:<13} {NOMBRES.get(dim, dim):<22} aristas: {por_dim[dim]:>2} · contrastes: "
              f"{sum(a['n_contrastes'] for a in filas_ar if a['dimension'] == dim):>3}")
    print(f"Series (H, dosis, frecuencia, fidelidad): {len(series)} · sin dimensión: {len(sin_dim)}")


if __name__ == "__main__":
    construir()
