"""Resume, para un vértice, lo que dicen condiciones.csv y contrastes.csv (sin modelos de lenguaje).
Uso: python3 hipercubo/consultar_vertice.py 101100"""
import csv
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
RAIZ = H.parent
PIEZAS = ["Capacidad", "Geometría", "Pérdida", "Modos", "Redondeo", "Identidad"]


def compat(bits, v):
    return all(b == "?" or b == c for b, c in zip(bits, v))


def vecinos(v):
    return [v[:i] + ("1" if v[i] == "0" else "0") + v[i + 1:] for i in range(6)]


def main(v):
    vert = {r["bits"]: r for r in csv.DictReader(open(RAIZ / "rubrica" / "vertices.csv", encoding="utf-8"))}
    cob = {r["bits"]: r for r in csv.DictReader(open(H / "vertices_cobertura.csv", encoding="utf-8"))}
    cond = list(csv.DictReader(open(H / "condiciones.csv", encoding="utf-8")))
    contr = list(csv.DictReader(open(H / "contrastes.csv", encoding="utf-8")))
    r = vert[v]
    print(f"# Datos del vértice {v}")
    print(f"Piezas activas: {r['piezas_activas']}")
    print(f"Factibilidad: {r['factibilidad']} (dudoso: {r['dudoso']}) · {r['justificacion']}")
    print(f"Construcción mínima: {r['construccion']}")
    print(f"Ejemplo del capítulo (preliminar): {r['ejemplo_capitulo'] or '—'}")
    c = cob[v]
    print(f"Evidencia: {c['evidencia']} · aristas limpias: {c['aristas_limpias'] or 'ninguna'}")
    print()
    firmes = [x for x in cond if x["bits"] == v]
    ambig = [x for x in cond if "?" in x["bits"] and compat(x["bits"], v)]
    print(f"## Condiciones en este vértice sin '?' ({len(firmes)})")
    for x in firmes:
        print(f"- {x['condicion_id']} [{x['locus']}] {x['descripcion'][:140]}")
    print(f"## Condiciones ambiguas compatibles con este vértice ({len(ambig)})")
    for x in ambig:
        print(f"- {x['condicion_id']} bits={x['bits']} [{x['locus']}] {x['descripcion'][:110]}")
    print()
    tocan = [x for x in contr if x["eje"] == "piezas" and (compat(x["bits_a"], v) or compat(x["bits_b"], v))]
    print(f"## Contrastes (eje piezas) que tocan este vértice ({len(tocan)})")
    for x in tocan:
        lado = "a" if x["bits_a"] == v else ("b" if x["bits_b"] == v else "ambig")
        print(f"- {x['comparacion_id']} | {x['bits_a']}→{x['bits_b']} (este vértice: {lado}) d={x['dist_min']}-{x['dist_max']} "
              f"cambian={x['bits_cambian'] or '-'} inciertos={x['bits_inciertos'] or '-'} limpia={x['limpia']} "
              f"{x['certeza']} | {x['resultado']} | {x['valor_a'][:30]} vs {x['valor_b'][:30]} | {x['metrica'][:40]} | "
              f"{x['ubicacion'][:45]} | fig={x['solo_figura']} | confusores: {x['confusores'][:110]}")
    otros = [x for x in contr if x["eje"] != "piezas" and (compat(x["bits_a"], v) or compat(x["bits_b"], v))]
    print(f"\n## Contrastes de otros ejes que tocan este vértice ({len(otros)})")
    for x in otros[:12]:
        print(f"- {x['comparacion_id']} eje={x['eje']} {x['bits_a']}/{x['bits_b']} {x['resultado']} {x['ubicacion'][:40]}")
    print("\n## Vecinos (distancia 1) y su evidencia")
    for u in vecinos(v):
        i = next(k for k in range(6) if u[k] != v[k])
        print(f"- {u} (pieza {i+1} {PIEZAS[i]}): {cob[u]['evidencia']}; aristas limpias {cob[u]['aristas_limpias'] or 'ninguna'}")


if __name__ == "__main__":
    main(sys.argv[1])
