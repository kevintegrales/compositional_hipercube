"""Valida extraccion/<paper_id>.json contra el formato de extraccion/instrucciones_fase2.md.
Uso: python3 extraccion/validar.py extraccion/<archivo>.json [más archivos]"""
import json
import re
import sys

EJES = {"piezas", "entorno", "horizonte", "estimador", "tamaño"}
RESULTADOS = {"a mejor que b", "b mejor que a", "a ≈ b", "mixto"}
CERTEZAS = {"establecido", "sugerido"}
CAMPOS_COMP = ["id", "eje", "a", "b", "tarea", "dominio", "metrica", "valor_a", "valor_b",
               "resultado", "ubicacion", "solo_figura", "confusores", "certeza"]


def validar(ruta):
    errores = []
    try:
        d = json.load(open(ruta, encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        return [f"JSON inválido: {e}"]
    for k in ["paper_id", "titulo", "enlace", "condiciones", "comparaciones"]:
        if k not in d:
            errores.append(f"falta campo raíz '{k}'")
    if errores:
        return errores
    pid = d["paper_id"]
    if not ruta.replace("\\", "/").endswith(f"extraccion/{pid}.json"):
        errores.append(f"el archivo debe llamarse extraccion/{pid}.json")
    conds = {}
    for c in d["condiciones"]:
        for k in ["id", "descripcion", "locus", "bits", "dudas"]:
            if k not in c:
                errores.append(f"condición {c.get('id')}: falta '{k}'")
        b = c.get("bits", "")
        if not re.fullmatch(r"[01?]{6}", b):
            errores.append(f"condición {c.get('id')}: bits '{b}' no es [01?]{{6}}")
        for k, v in (c.get("dudas") or {}).items():
            if k not in "123456" or len(k) != 1:
                errores.append(f"condición {c.get('id')}: clave de duda '{k}' debe ser 1..6")
        if "?" in b:
            for i, ch in enumerate(b):
                if ch == "?" and str(i + 1) not in (c.get("dudas") or {}):
                    errores.append(f"condición {c.get('id')}: bit {i+1} es '?' sin explicación en dudas")
        if c.get("id") in conds:
            errores.append(f"condición duplicada {c.get('id')}")
        conds[c.get("id")] = c
    ids = set()
    for x in d["comparaciones"]:
        for k in CAMPOS_COMP:
            if k not in x:
                errores.append(f"comparación {x.get('id')}: falta '{k}'")
        if x.get("id") in ids:
            errores.append(f"comparación duplicada {x.get('id')}")
        ids.add(x.get("id"))
        if x.get("eje") not in EJES:
            errores.append(f"comparación {x.get('id')}: eje '{x.get('eje')}' inválido")
        if x.get("resultado") not in RESULTADOS:
            errores.append(f"comparación {x.get('id')}: resultado '{x.get('resultado')}' inválido")
        if x.get("certeza") not in CERTEZAS:
            errores.append(f"comparación {x.get('id')}: certeza '{x.get('certeza')}' inválida")
        if not str(x.get("ubicacion", "")).strip():
            errores.append(f"comparación {x.get('id')}: ubicación vacía")
        if not isinstance(x.get("confusores"), list):
            errores.append(f"comparación {x.get('id')}: confusores debe ser lista")
        for lado in ("a", "b"):
            if x.get(lado) not in conds:
                errores.append(f"comparación {x.get('id')}: '{lado}' = {x.get(lado)} no es una condición")
        if x.get("a") in conds and x.get("b") in conds:
            if conds[x["a"]]["locus"] != conds[x["b"]]["locus"]:
                errores.append(f"comparación {x.get('id')}: locus distinto entre a y b")
            if x.get("eje") == "piezas" and x["a"] == x["b"]:
                errores.append(f"comparación {x.get('id')}: eje piezas con a == b")
        if x.get("solo_figura") is True and not (x.get("valor_a") == "solo figura" == x.get("valor_b")):
            errores.append(f"comparación {x.get('id')}: solo_figura=true exige valor_a = valor_b = 'solo figura'")
    return errores


if __name__ == "__main__":
    total = 0
    for ruta in sys.argv[1:]:
        e = validar(ruta)
        total += len(e)
        print(f"{ruta}: " + ("OK" if not e else "\n  " + "\n  ".join(e)))
    sys.exit(1 if total else 0)
