"""Une corpus/parcial/*.csv y corpus/semilla.csv en corpus/corpus.csv aplicando las decisiones
del orquestador sobre duplicados y casos dudosos (ver DECISIONES). Determinista."""
import csv, glob, os

# paper_id -> (incluido_final, motivo_del_orquestador)
DECISIONES = {
    # Regla: una comparación solo en figura (sin cifra en el texto) es admisible si es controlada;
    # en la Fase 2 se registra la dirección y "solo figura", nunca una cifra leída a ojo.
    "schmidt2024lapo": ("sí", "admitido: ablación VQ vs sin VQ controlada; solo figura"),
    "nikulin2025lapdistractors": ("sí", "admitido: FSQ vs sin cuantización; solo figura"),
    "bu2025laof": ("sí", "admitido: VQ vs VAE continuo; solo figura; confusor KL"),
    "wang2026highfreqlatent": ("sí", "admitido: VAE continuo vs VQ-VAE en chunks de acción; solo figura"),
    "supports2026": ("sí", "admitido: MSE vs HL-Gauss en TD3; solo figura"),
    "song2025decodingreg": ("sí", "admitido: cabeza MSE vs bins/decodificadora; solo figura"),
    "cohen2025simulus": ("sí", "admitido: regresión vs clasificación de recompensa/valor; solo figura"),
    "baek2025discretejepa": ("sí", "admitido con confusores (arquitectura, hiperparámetros); lo pide el capítulo"),
    "zhu2025contrec": ("sí", "admitido: sustitución del tokenizador continuo por VQ; igualdad del resto a verificar en Fase 2"),
    "boduljak2025vfmf": ("sí", "admitido: determinista vs difusión; arquitectura base a verificar en Fase 2"),
    "sun2022distrib": ("no", "excluido: además cambia el actor (confusor no aislable) y solo hay curvas"),
    "micheli2024deltairis": ("no", "excluido: quitar tokens continuos de una entrada mixta no es un cambio de bits sobre un mismo locus"),
    "yang2025latentdenoise": ("no", "excluido: el ruido es regularizador de entrenamiento, no control de capacidad"),
    "viq2026": ("no", "excluido: los cambios entre cuantizadores no distinguen bits"),
    "yu2024multitask": ("eje", "VQ vs LFQ: mismo vértice; solo figura"),
    # duplicado con veredictos opuestos: prevalece el grupo que cita la tabla concreta
    "meo2025gitstorm": ("sí", "Tabla 7: VQ-VAE vs one-hot en el estado (bit 2); la Fig. 15 citada por otro grupo no aplica"),
}

def leer(f):
    return list(csv.DictReader(open(f, encoding="utf-8")))

filas = {}
for f in sorted(glob.glob("corpus/parcial/*.csv")):
    grupo = os.path.basename(f)[:-4]
    for r in leer(f):
        pid = r["paper_id"].strip()
        r["grupo"] = grupo
        if pid in filas:  # duplicado: conservar el veredicto 'sí' con ubicación
            if filas[pid]["incluido"] == "sí":
                continue
        filas[pid] = r

# semillas de exclusión probable que nadie revisó
for r in leer("corpus/semilla.csv"):
    if r["paper_id"] not in filas:
        filas[r["paper_id"]] = {"paper_id": r["paper_id"], "titulo": r["titulo"], "año": r["año"],
            "enlace": r["enlace"], "dominio": r["dominio"], "incluido": "no",
            "motivo": f"semilla no candidata: {r['nota']}", "piezas": "", "ubicacion": "", "grupo": "semilla"}

out = []
for pid, r in sorted(filas.items()):
    inc, mot = r["incluido"], r["motivo"]
    if pid in DECISIONES:
        inc, nota = DECISIONES[pid]
        mot = f"{mot} || orquestador: {nota}"
    out.append({"paper_id": pid, "titulo": r["titulo"], "año": r["año"], "enlace": r["enlace"],
                "dominio": r["dominio"], "incluido": inc, "motivo": mot, "piezas": r.get("piezas", ""),
                "ubicacion": r.get("ubicacion", ""), "grupo": r["grupo"],
                "pdf_local": "sí" if os.path.exists(f"papers/{pid}.pdf") and os.path.getsize(f"papers/{pid}.pdf") > 50000 else "no"})

with open("corpus/corpus.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
from collections import Counter
print(Counter(r["incluido"] for r in out), len(out))
print("incluidos sin PDF local:", [r["paper_id"] for r in out if r["incluido"] in ("sí","eje") and r["pdf_local"]=="no"])
