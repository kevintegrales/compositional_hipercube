"""Fase 4 SV: genera las fichas de la Tarea B (y una de la Tarea A) a partir del cruce. Determinista, sin LLM.
Toda cifra sale de sueno_vigilia/extraccion/*.json (vía construir_b) con su ubicación; nada se interpreta aquí.
Uso (desde la raíz): python3 sueno_vigilia/fichas/generar_fichas.py
Salida: sueno_vigilia/fichas/{D0..D8,fidelidad,contexto,sin_dimension,tarea_a}.md"""
import contextlib
import csv
import io
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
SV = RAIZ / "sueno_vigilia"
sys.path.insert(0, str(SV / "cruce"))
import construir_b as B  # noqa: E402

OUT = SV / "fichas"
DEF = {
    "D0": ("Hay sueño", "Si el algoritmo tiene fase de sueño. Apagarla es la ablación más básica."),
    "D1": ("Fuente", "De dónde sale lo soñado: generado por un modelo, datos reales guardados, ruido o mezcla."),
    "D2": ("Ancla", "Desde dónde parte cada sueño generado: prior libre, etiqueta, ejemplo real o estadística."),
    "D3": ("Función del aprendiz", "Para qué se entrena con el sueño: percibir, actuar, recordar, incorporar, generar o anticipar."),
    "D4": ("Señal", "Contra qué se compara lo que el aprendiz produce sobre el sueño."),
    "D5": ("Reestructuración", "Si el modelo cambia de estructura en el ciclo de sueño (refactoriza, comprime, expande, poda…)."),
    "D6": ("Longitud y cierre", "Un paso o secuencia; si un valor aprendido cierra el horizonte. H va como serie."),
    "D7": ("Curación", "Si se filtran los sueños antes de entrenar."),
    "D8": ("Dosis y frecuencia", "Cuánto se sueña y cada cuánto se duerme (serie, no arco)."),
    "fidelidad": ("Fidelidad", "Calidad de lo soñado: generador perfecto o imperfecto, temperatura, ruido (serie)."),
}


def enlaces():
    e = {}
    for p in (SV / "extraccion").glob("*.json"):
        d = json.load(open(p, encoding="utf-8"))
        e[d["paper_id"]] = (d.get("titulo", ""), d.get("enlace", ""))
    return e


def corto(t, n=70):
    t = re.sub(r"\s+", " ", str(t or "")).strip()
    return t if len(t) <= n else t[: n - 1] + "…"


def esc(t):
    return str(t or "").replace("|", "\\|")


def gana(c):
    return c["x"] if c["direccion"] == "a mejor que b" else c["y"] if c["direccion"] == "b mejor que a" else "="


def ficha_dim(dim, aristas, filas_cmo, series, links):
    nombre, df = DEF[dim]
    claves = sorted(k for k in aristas if k.split(":")[0].split(".")[0] == dim)
    L = [f"# {dim} · {nombre}", "", f"_{df}_", "",
         "Ficha generada por `sueno_vigilia/fichas/generar_fichas.py` a partir del cruce verificado (Fase 5). "
         "Las cifras están copiadas de los papers; «solo figura» = la comparación está en una figura sin números.", ""]
    if claves:
        L += ["## Arcos con comparaciones", "",
              "| Arco | Estado | Comparaciones | Limpias | A favor del 1.º | A favor del 2.º | Empate/mixto | Solo figura | Papers |",
              "|---|---|---|---|---|---|---|---|---|"]
        for k in claves:
            cs = aristas[k]
            x, y = k.split(": ", 1)[1].split(" — ")
            g = Counter(gana(c) for c in cs)
            L.append(f"| `{k}` | {'revisado' if any(c['rol'] == 'limpio' for c in cs) else 'dudoso'} | {len(cs)} | "
                     f"{sum(c['rol'] == 'limpio' for c in cs)} | {g[x]} | {g[y]} | {g['=']} | "
                     f"{sum(c['solo_figura'] == 'sí' for c in cs)} | {len({c['paper_id'] for c in cs})} |")
        L += ["", "## Ablaciones limpias (establecido)", ""]
        limpias = [c for k in claves for c in aristas[k] if c["rol"] == "limpio"]
        if limpias:
            L += ["| Paper | Fila | a → b | Métrica | Valor a | Valor b | Resultado | Dominio | Ubicación |", "|---|---|---|---|---|---|---|---|---|"]
            for c in sorted(limpias, key=lambda c: (c["paper_id"], c["cmo_id"])):
                tit, url = links.get(c["paper_id"], ("", ""))
                L.append(f"| [{c['paper_id']}]({url}) | {c['cmo_id'].split('_')[-1]} | {c['x']} → {c['y']} | {esc(corto(c['metrica'], 50))} | "
                         f"{esc(corto(c['valor_a'], 40))} | {esc(corto(c['valor_b'], 40))} | {c['direccion']} | {c['ctx_dominio'] or '?'} | {esc(corto(c['ubicacion'], 45))} |")
        else:
            L.append("Ninguna. Todas las comparaciones de esta dimensión son `sugerido`.")
        # por dominio
        dom = defaultdict(Counter)
        for k in claves:
            for c in aristas[k]:
                dom[c["ctx_dominio"] or "?"][k] += 1
        L += ["", "## Comparaciones por dominio", "", "| Dominio | " + " | ".join(f"`{k}`" for k in claves) + " |",
              "|---|" + "---|" * len(claves)]
        for d in sorted(dom):
            L.append(f"| {d} | " + " | ".join(str(dom[d][k] or "·") for k in claves) + " |")
    else:
        L += ["## Arcos con comparaciones", "", "**Ninguno.** El corpus no contiene ninguna comparación entre "
              "dos valores de esta dimensión (brecha)."]
    # mecanismos declarados
    decl = []
    for f in filas_cmo:
        if f["eje_b"] == "sueño" and re.search(rf"(^|[ ;|]){re.escape(dim)}[\.\[: ]", f["mecanismo"] or "") and f["mecanismo_declarado"]:
            decl.append(f)
    vistos, items = set(), []
    for f in decl:
        if f["paper_id"] in vistos:
            continue
        vistos.add(f["paper_id"])
        items.append(f"- **{f['paper_id']}** ({f['cmo_id'].split('_')[-1]}): {esc(corto(f['mecanismo_declarado'], 260))}")
    if items:
        L += ["", "## Por qué funciona, según los propios papers (un ejemplo por paper)", ""] + items[:15]
    # series
    ser = [s for s in series if s["dimension"].split(".")[0] == dim]
    if ser:
        L += ["", f"## Series ({len(ser)} filas; no forman arcos)", "",
              "| Paper | Fila | Cambio | Métrica | Valor a | Valor b | Resultado | Ubicación |", "|---|---|---|---|---|---|---|---|"]
        for s in sorted(ser, key=lambda s: (s["solo_figura"] == "sí", s["paper_id"]))[:40]:
            L.append(f"| {s['paper_id']} | {s['cmo_id'].split('_')[-1]} | {esc(corto(s['x'], 25))} → {esc(corto(s['y'], 25))} | {esc(corto(s['metrica'], 40))} | "
                     f"{esc(corto(s['valor_a'], 30))} | {esc(corto(s['valor_b'], 30))} | {s['direccion']} | {esc(corto(s['ubicacion'], 35))} |")
        if len(ser) > 40:
            L.append(f"\n_{len(ser) - 40} filas más en `sueno_vigilia/cruce/series.csv`._")
    return "\n".join(L) + "\n"


def ficha_contexto():
    filas = list(csv.DictReader(open(SV / "cruce" / "mapa_contexto.csv", encoding="utf-8")))
    L = ["# Contexto · ¿cambia el efecto según la situación?", "",
         "Cada tabla cruza los arcos con un rasgo del problema (`mapa_contexto.csv`). Celda = comparaciones "
         "(a favor del 1.º valor : a favor del 2.º). «?» = el paper no declara el rasgo. Generado por script.", ""]
    por_rasgo = defaultdict(list)
    for f in filas:
        if int(f["n"]) >= 1:
            por_rasgo[f["rasgo"]].append(f)
    for rasgo, fs in por_rasgo.items():
        valores = sorted({f["valor"] for f in fs})
        arcos = sorted({f["arista"] for f in fs})
        L += [f"## {rasgo}", "", "| Arco | " + " | ".join(valores) + " |", "|---|" + "---|" * len(valores)]
        idx = {(f["arista"], f["valor"]): f for f in fs}
        for a in arcos:
            celdas = []
            for v in valores:
                f = idx.get((a, v))
                celdas.append(f"{f['n']} ({f['gana_x']}:{f['gana_y']})" if f else "·")
            L.append(f"| `{a}` | " + " | ".join(celdas) + " |")
        L.append("")
    return "\n".join(L)


GRUPOS = {
    "Arquitectura o tipo del generador": r"ensembl|ensamb|arquitect|gaussian|categ|latente|modelo único|transformer|rssm|tipo de modelo",
    "Corrección o penalización de lo soñado": r"incertid|uncertain|penal|conservad|pessim|lipschitz|regulariz",
    "Qué se elige soñar (priorización, selección)": r"prior|selecc|select|hindsight|curr[ií]cul|muestreo|sampling|importance",
    "Regla sináptica o local (downscaling, decaimiento)": r"downscal|decaim|decay|homeost|sináp|synap|stdp",
    "Espacio o dirección del replay (oculto, hacia atrás)": r"oculto|hidden|internal|rasgo|feature|backward|bidirec|hacia atr|predecesor",
    "Estimador u objetivo del valor": r"td-?k|n-step|1-step|bootstrap|objetivo de valor|target|λ|lambda|gae|retorno",
    "Tipo de etiqueta (dura, blanda, destilación)": r"blanda|soft|dura|hard|distil|destil|logit",
}


def ficha_sin_dimension():
    filas = list(csv.DictReader(open(SV / "cruce" / "sin_dimension.csv", encoding="utf-8")))
    L = ["# Cambios del sueño sin dimensión · candidatos (conjetura)", "",
         f"{len(filas)} filas de {len({f['paper_id'] for f in filas})} papers cambian algo del sueño que no cabe en D0–D8. "
         "Se agrupan por palabras clave (heurística del script, no una codificación): un grupo que aparece en "
         "varios papers es **candidato** a dimensión nueva. Es una **conjetura** hasta recodificar.", ""]
    asign = defaultdict(list)
    for f in filas:
        t = f["cambio"].lower()
        g = next((k for k, p in GRUPOS.items() if re.search(p, t)), "Otros")
        asign[g].append(f)
    L += ["| Grupo | Filas | Papers |", "|---|---|---|"]
    for g, fs in sorted(asign.items(), key=lambda kv: -len({f['paper_id'] for f in kv[1]})):
        L.append(f"| {g} | {len(fs)} | {len({f['paper_id'] for f in fs})} |")
    for g, fs in sorted(asign.items(), key=lambda kv: -len({f['paper_id'] for f in kv[1]})):
        if g == "Otros":
            continue
        L += ["", f"## {g}", ""]
        vistos = set()
        for f in fs:
            if f["paper_id"] in vistos:
                continue
            vistos.add(f["paper_id"])
            L.append(f"- {f['paper_id']} ({f['cmo_id'].split('_')[-1]}): {esc(corto(f['cambio'].replace('sin_dimension:', ''), 160))} "
                     f"→ {f['direccion']} ({esc(corto(f['ubicacion'], 40))})")
    return "\n".join(L) + "\n"


def ficha_tarea_a():
    U = SV / "cruce" / "hipercubo_union"
    G = RAIZ / "hipercubo"

    def firmes(d):
        """vértice -> papers con al menos una condición SIN «?» en ese vértice (evidencia firme)."""
        out = defaultdict(set)
        for r in csv.DictReader(open(d / "condiciones.csv", encoding="utf-8")):
            if r["ambigua"] == "no":
                out[r["vertices"]].add(r["paper_id"])
        return {v: ";".join(sorted(ps)) for v, ps in out.items()}
    g, u = firmes(G), firmes(U)
    sv_ids = {r["paper_id"] for r in csv.DictReader(open(SV / "corpus" / "corpus_sv.csv", encoding="utf-8")) if r["incluido"] == "sí"}
    contr = list(csv.DictReader(open(U / "contrastes.csv", encoding="utf-8")))
    sv_c = [c for c in contr if c["paper_id"] in sv_ids and c["eje"] == "piezas"]
    # Papers SV que no están ya en el corpus general: es el conjunto que el informe final llama «los 93 artículos de sueño-vigilia».
    gen_ids = {r["paper_id"] for r in csv.DictReader(open(G / "condiciones.csv", encoding="utf-8"))}
    solo_cond = [r for r in csv.DictReader(open(U / "condiciones.csv", encoding="utf-8")) if r["paper_id"] not in gen_ids]
    solo_c = [c for c in contr if c["paper_id"] not in gen_ids]
    solo_p = [c for c in solo_c if c["eje"] == "piezas"]
    directos = [c for c in solo_p if c["dist_exacta"] == "sí" and c["dist_max"] == "1"]
    union_ids = {r["paper_id"] for r in csv.DictReader(open(U / "condiciones.csv", encoding="utf-8"))}
    L = ["# Tarea A · el paquete de 6 piezas en el sueño-vigilia", "",
         "Generado por script desde `cruce/hipercubo_union/` (corpus general + SV) y `hipercubo/` (solo general).", "",
         f"- Papers con condiciones: general {len(gen_ids)}, unión {len(union_ids)}.",
         f"- Vértices con evidencia firme: general {len(g)}, unión {len(u)}.",
         f"- Papers SV que no están en el corpus general: {len({r['paper_id'] for r in solo_cond})}, con "
         f"{len(solo_cond)} condiciones ({sum(r['ambigua'] == 'sí' for r in solo_cond)} con «?») y {len(solo_c)} comparaciones "
         f"codificadas con los seis bits ({len(solo_p)} del eje piezas); limpias: {sum(c['limpia'] == 'sí' for c in solo_p)}; "
         f"contrastes directos (distancia exacta 1): {len(directos)} ({', '.join(c['comparacion_id'] for c in directos) or '—'}).",
         f"- Contrastes de piezas de todos los papers del corpus SV, incluidos los {len(sv_ids & gen_ids)} que también están en el "
         f"general: {len(sv_c)}; limpios: {sum(c['limpia'] == 'sí' for c in sv_c)}.", "",
         "## Vértices firmes nuevos (solo los alcanza el corpus SV)", "", "| Vértice | Papers |", "|---|---|"]
    for v in sorted(set(u) - set(g)):
        L.append(f"| `{v}` | {esc(corto(u[v], 160))} |")
    L += ["", "## Comparaciones que pueden tocar la pieza 6 (identidad exacta)", "",
          "| Comparación | a | b | Distancia (mín–máx) | Certeza | Resultado |", "|---|---|---|---|---|---|"]
    for c in contr:
        if c["eje"] == "piezas" and c["paper_id"] in sv_ids and ("?" in c["bits_a"][5] + c["bits_b"][5] or c["bits_a"][5] != c["bits_b"][5]):
            L.append(f"| {c['comparacion_id']} | `{c['bits_a']}` | `{c['bits_b']}` | {c['dist_min']}–{c['dist_max']} | {c['certeza']} | {c['resultado']} |")
    fase = Counter()
    for p in (SV / "extraccion").glob("*.json"):
        for cnd in json.load(open(p, encoding="utf-8")).get("condiciones", []):
            fase[cnd.get("fase", "?")] += 1
    L += ["", "## Condiciones por fase", "", "| Fase | Condiciones |", "|---|---|"] + [f"| {k} | {v} |" for k, v in fase.most_common()]
    return "\n".join(L) + "\n"


def main():
    with contextlib.redirect_stdout(io.StringIO()):
        aristas = B.construir()
    filas = list(csv.DictReader(open(SV / "cruce" / "cmo.csv", encoding="utf-8")))
    series = list(csv.DictReader(open(SV / "cruce" / "series.csv", encoding="utf-8")))
    # normalizar nombre de serie: D6.H, D8, D8.dosis -> D6 / D8 / fidelidad
    for s in series:
        s["dimension"] = "fidelidad" if s["dimension"] == "fidelidad" else s["dimension"]
    links = enlaces()
    OUT.mkdir(exist_ok=True)
    for dim in DEF:
        (OUT / f"{dim}.md").write_text(ficha_dim(dim, aristas, filas, series, links), encoding="utf-8")
    (OUT / "contexto.md").write_text(ficha_contexto(), encoding="utf-8")
    (OUT / "sin_dimension.md").write_text(ficha_sin_dimension(), encoding="utf-8")
    (OUT / "tarea_a.md").write_text(ficha_tarea_a(), encoding="utf-8")
    print("fichas:", sorted(p.name for p in OUT.glob("*.md")))


if __name__ == "__main__":
    main()
