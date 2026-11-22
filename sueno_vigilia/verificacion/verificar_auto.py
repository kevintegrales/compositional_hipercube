"""Verificación automática de las cifras de la Tarea B (Fase 5, parte determinista, sin LLM).

Para cada fila CMO con cifras, comprueba que los números copiados en valor_a y valor_b aparezcan en el texto
del paper (papers/<paper_id>.txt) y que la ubicación citada (Tabla/Figura/Sección + número) exista.
No juzga el criterio (si es una ablación limpia): eso lo revisan los subagentes de verificacion/criterio_*.

Uso (desde la raíz): python3 sueno_vigilia/verificacion/verificar_auto.py
Salida: sueno_vigilia/verificacion/auto.csv y un resumen en consola.
Estados: ok (todas las cifras están), parcial (alguna falta), no_encontrado (ninguna está),
         solo_figura (no hay cifras que verificar), sin_cifras (texto sin números), sin_texto.
"""
import csv
import re
import unicodedata
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
CMO = RAIZ / "sueno_vigilia" / "cruce" / "cmo.csv"
SALIDA = RAIZ / "sueno_vigilia" / "verificacion" / "auto.csv"
NUM = re.compile(r"(?<![\d])(?:\d+(?:[.,]\d+)?|[.,]\d+)")
UBIC = re.compile(r"(?i:(tabla|table|figura|figure|fig\.?|secci[oó]n|section|sec\.?|ap[eé]ndice|appendix))\s*([A-Z]?\d+[A-Za-z]?|[IVX]+\b)")
EQUIV = {"tabla": "table", "figura": "figure", "fig": "figure", "fig.": "figure", "sección": "section",
         "seccion": "section", "sec": "section", "sec.": "section", "apéndice": "appendix", "apendice": "appendix"}


def normalizar(t):
    t = unicodedata.normalize("NFKC", t)
    t = t.replace("−", "-").replace("–", "-").replace(" ", " ")
    return re.sub(r"\s+", " ", t)


def numeros(valor):
    """Números significativos de un valor copiado (se ignoran enteros de 1 dígito: aparecen en todas partes)."""
    out = []
    for n in NUM.findall(valor or ""):
        n = n.replace(",", ".")
        if n.startswith("."):
            n = "0" + n
        if "." not in n and len(n) < 2:
            continue
        out.append(n)
    return out


def en_texto(n, texto):
    variantes = {n, n.replace(".", ",")}
    if n.startswith("0."):
        variantes.add(n[1:])
    if "." in n:
        ent, dec = n.split(".")
        variantes.add(f"{ent}.{dec.rstrip('0')}" if dec.rstrip("0") else ent)
    return any(re.search(rf"(?<![\d]){re.escape(v)}(?![\d])", texto) for v in variantes if v)


def ubicaciones(ubic, texto):
    res = []
    for tipo, num in UBIC.findall(ubic or ""):
        t = EQUIV.get(tipo.lower(), tipo.lower())
        patrones = {"table": r"table|tabla", "figure": r"fig(?:ure|\.)?|figura", "section": r"sec(?:tion|\.)?|secci[oó]n|\b",
                    "appendix": r"appendix|ap[eé]ndice|\b"}.get(t, re.escape(t))
        if re.fullmatch(r"[ivx]+", num):  # romano en minúscula: casi siempre es una palabra («tabla incluida»)
            continue
        base = re.sub(r"(?<=\d)[A-Za-z]$", "", num)  # «6a» -> «6»: la letra del panel no siempre va pegada
        ok = bool(re.search(rf"(?:{patrones})\s*(?:{re.escape(num)}|{re.escape(base)})\b", texto, re.I))
        res.append((f"{tipo} {num}", ok))
    return res


def main():
    filas = list(csv.DictReader(open(CMO, encoding="utf-8")))
    cache, out = {}, []
    for r in filas:
        if r["tipo"] == "afirmacion":
            continue
        pid = r["paper_id"]
        if pid not in cache:
            p = RAIZ / "papers" / f"{pid}.txt"
            cache[pid] = normalizar(p.read_text(encoding="utf-8", errors="ignore")) if p.exists() else None
        texto = cache[pid]
        nums = numeros(r["valor_a"]) + numeros(r["valor_b"])
        if texto is None:
            estado, faltan = "sin_texto", ""
        elif r["solo_figura"] == "sí":
            estado, faltan = "solo_figura", ""
        elif not nums:
            estado, faltan = "sin_cifras", ""
        else:
            falt = [n for n in nums if not en_texto(n, texto)]
            estado = "ok" if not falt else ("no_encontrado" if len(falt) == len(nums) else "parcial")
            faltan = " ".join(falt)
        ubs = ubicaciones(r["ubicacion"], texto or "") if texto else []
        out.append({"paper_id": pid, "cmo_id": r["cmo_id"], "certeza": r["certeza"], "eje_b": r["eje_b"],
                    "rol_arista": r["rol_arista"], "arista": r["arista"], "estado_cifras": estado,
                    "cifras_no_halladas": faltan,
                    "ubicacion_ok": "sí" if ubs and all(o for _, o in ubs) else ("no" if ubs else "sin_ref"),
                    "ubicaciones_no_halladas": "; ".join(u for u, o in ubs if not o),
                    "valor_a": r["valor_a"], "valor_b": r["valor_b"], "ubicacion": r["ubicacion"]})
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    with open(SALIDA, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    print(f"Filas revisadas: {len(out)}")
    print("Cifras:", dict(Counter(o["estado_cifras"] for o in out)))
    print("Ubicación:", dict(Counter(o["ubicacion_ok"] for o in out)))
    est = [o for o in out if o["certeza"] == "establecido" and o["eje_b"] == "sueño"]
    print("Establecidos de sueño:", dict(Counter(o["estado_cifras"] for o in est)))


if __name__ == "__main__":
    main()
