"""Valida sueno_vigilia/extraccion/<paper_id>.json contra sueno_vigilia/rubrica_sv.md (v2).
Reutiliza extraccion/validar.py para la parte de los 6 bits (Tarea A) y agrega la parte SV (Tarea B).
Uso: python3 sueno_vigilia/validar.py sueno_vigilia/extraccion/<archivo>.json [más archivos]"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "extraccion"))
import validar as validar_a  # noqa: E402

COMODIN = {"?", "na"}
NIVELES = {"nucleo", "imaginacion", "replay_generado", "replay_real", "frontera"}
FASES = {"vigilia", "sueño", "ambas"}
D0 = {"no", "sí"}
D1 = {"generada", "real_guardada", "ruido", "mezcla"}
D2 = {"libre", "condicionado", "anclado_real", "estadistico", "mezcla"}
D3 = {"percibir", "actuar", "recordar", "incorporar", "generar", "anticipar"}
D4 = {"causa_conocida", "busqueda_verificada", "critico", "recompensa_tarea", "maestro",
      "autosupervisada", "regla_local", "etiqueta_real"}
D5 = {"no", "refactoriza", "comprime", "memoriza", "expande", "poda"}
D5_OBJ = {"generador", "aprendiz", "na"}
LONG = {"un_paso", "secuencia"}
CIERRE = {"truncado", "valor_aprendido"}
D7 = {"ninguna", "filtro"}
EJE_B = {"sueño", "vigilia", "sistema"}
TIPOS = {"ablacion", "ablacion_multiple", "control_mismo_generador", "entre_sistemas", "afirmacion"}
DIRS = {"a mejor que b", "b mejor que a", "a ≈ b", "mixto"}
CERTEZAS = {"establecido", "sugerido"}
RES = {"eficiencia", "rendimiento_final", "olvido", "generalizacion", "computo", "otro"}
CTX = {
    "dominio": {"rl", "composicional", "percepcion", "continuo", "lenguaje", "mixto"},
    "presupuesto": {"restringido", "amplio", "mixto"},
    "no_estacionario": {"sí", "no", "mixto"},
    "estocastico": {"sí", "no", "mixto"},
    "horizonte": {"corto", "largo", "mixto"},
    "observacion": {"estado", "imagen", "simbolica", "texto", "mixto"},
}
CAMPOS_CMO = ["id", "eje_b", "a", "b", "mecanismo", "contexto", "tarea", "resultado_tipo", "metrica",
              "valor_a", "valor_b", "direccion", "ubicacion", "solo_figura", "tipo", "confusores",
              "control_descrito", "certeza"]


def _uno(v, permitidos, donde, err):
    if not isinstance(v, str):
        err.append(f"{donde}: se esperaba un texto, llegó {type(v).__name__}")
    elif v not in permitidos | COMODIN:
        err.append(f"{donde}: '{v}' no está en {sorted(permitidos)} ni es ?/na")


def _lista(v, permitidos, donde, err):
    vals = v if isinstance(v, list) else [x.strip() for x in str(v).split(";")]
    for x in vals:
        _uno(x, permitidos, donde, err)


def validar_sv(d):
    err = []
    if d.get("nivel") not in NIVELES:
        err.append(f"nivel '{d.get('nivel')}' inválido")
    for c in d.get("condiciones", []):
        if "fase" in c and c["fase"] not in FASES:
            err.append(f"condición {c.get('id')}: fase '{c['fase']}' inválida")
    sv = d.get("sv")
    if sv is None:
        return err + ["falta el bloque 'sv' (si el paper no aporta a la Tarea B, usa variantes: [] y cmo: [])"]
    for k in ["roles", "variantes", "cmo"]:
        if k not in sv:
            err.append(f"sv: falta '{k}'")
    if err:
        return err
    var_ids = set()
    for v in sv["variantes"]:
        vid = v.get("id")
        var_ids.add(vid)
        _uno(v.get("D0"), D0, f"variante {vid} D0", err)
        d5 = v.get("D5", {})
        if not isinstance(d5, dict):
            err.append(f"variante {vid}: D5 debe ser objeto {{valor, objeto}}")
        else:
            _uno(d5.get("valor"), D5, f"variante {vid} D5.valor", err)
            _uno(d5.get("objeto"), D5_OBJ, f"variante {vid} D5.objeto", err)
        for s in v.get("sueños", []):
            w = f"variante {vid} sueño {s.get('nombre')}"
            _uno(s.get("D1"), D1, f"{w} D1", err)
            _uno(s.get("D2"), D2, f"{w} D2", err)
            _lista(s.get("D3"), D3, f"{w} D3", err)
            _lista(s.get("D4"), D4, f"{w} D4", err)
            d6 = s.get("D6", {})
            if not isinstance(d6, dict):
                err.append(f"{w}: D6 debe ser objeto {{longitud, H, cierre}}")
            else:
                _uno(d6.get("longitud"), LONG, f"{w} D6.longitud", err)
                _uno(d6.get("cierre"), CIERRE, f"{w} D6.cierre", err)
            _uno(s.get("D7"), D7, f"{w} D7", err)
            if not isinstance(s.get("D8", {}), dict):
                err.append(f"{w}: D8 debe ser objeto {{dosis, frecuencia}}")
            for k in ("D1", "D2", "D7"):
                if s.get(k) == "?" and k not in (s.get("dudas") or {}):
                    err.append(f"{w}: {k} = ? sin explicación en dudas")
    ids = set()
    for m in sv["cmo"]:
        mid = m.get("id")
        for k in CAMPOS_CMO:
            if k not in m:
                err.append(f"cmo {mid}: falta '{k}'")
        if mid in ids:
            err.append(f"cmo duplicado {mid}")
        ids.add(mid)
        if m.get("eje_b") not in EJE_B:
            err.append(f"cmo {mid}: eje_b '{m.get('eje_b')}' inválido")
        if m.get("tipo") not in TIPOS:
            err.append(f"cmo {mid}: tipo '{m.get('tipo')}' inválido")
        if m.get("tipo") != "afirmacion":
            if m.get("direccion") not in DIRS:
                err.append(f"cmo {mid}: direccion '{m.get('direccion')}' inválida")
            for lado in ("a", "b"):
                if m.get(lado) not in var_ids:
                    err.append(f"cmo {mid}: '{lado}' = {m.get(lado)} no es una variante")
        if m.get("certeza") not in CERTEZAS:
            err.append(f"cmo {mid}: certeza '{m.get('certeza')}' inválida")
        if m.get("certeza") == "establecido":
            if m.get("tipo") != "ablacion" or m.get("control_descrito") != "sí":
                err.append(f"cmo {mid}: establecido exige tipo ablacion y control_descrito sí")
            if "actualizaciones_no_igualadas" in (m.get("confusores") or []):
                err.append(f"cmo {mid}: establecido incompatible con actualizaciones_no_igualadas")
        if m.get("resultado_tipo") not in RES:
            err.append(f"cmo {mid}: resultado_tipo '{m.get('resultado_tipo')}' inválido")
        if not str(m.get("ubicacion", "")).strip():
            err.append(f"cmo {mid}: ubicación vacía")
        if not isinstance(m.get("mecanismo"), list):
            err.append(f"cmo {mid}: mecanismo debe ser lista")
        if not isinstance(m.get("confusores"), list):
            err.append(f"cmo {mid}: confusores debe ser lista")
        if m.get("solo_figura") is True and not (m.get("valor_a") == "solo figura" == m.get("valor_b")):
            err.append(f"cmo {mid}: solo_figura=true exige valor_a = valor_b = 'solo figura'")
        for k, permitidos in CTX.items():
            v = (m.get("contexto") or {}).get(k)
            if v is not None and v != "":
                _uno(v, permitidos, f"cmo {mid} contexto.{k}", err)
    return err


def validar(ruta):
    err = validar_a.validar(ruta)
    if err and err[0].startswith("JSON inválido"):
        return err
    d = json.load(open(ruta, encoding="utf-8"))
    return err + validar_sv(d)


if __name__ == "__main__":
    total = 0
    for ruta in sys.argv[1:]:
        e = validar(ruta)
        total += len(e)
        print(f"{ruta}: " + ("OK" if not e else "\n  " + "\n  ".join(e)))
    sys.exit(1 if total else 0)
