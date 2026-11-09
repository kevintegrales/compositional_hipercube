"""Genera rubrica/vertices.csv: los 64 vértices de {0,1}^6 con su factibilidad.

Determinista. Los criterios están en rubrica/rubrica.md («Factibilidad de los 64 vértices»);
este script solo los aplica. Uso:  python rubrica/generar_vertices.py
"""

import csv
from itertools import product
from pathlib import Path

PIEZAS = ["Capacidad", "Geometría", "Pérdida", "Modos", "Redondeo", "Identidad"]

# Fragmentos para describir una construcción mínima de cada vértice (bit -> (si 0, si 1)).
FRAG = [
    ("sin cuello de botella explícito",
     "capacidad acotada (pocos bits por unidad: código discreto, ruido calibrado o esparsidad)"),
    ("entregado como vector con métrica",
     "entregado en base de indicadores (one-hot o probabilidades sobre K códigos)"),
    ("predicción entrenada por regresión",
     "predicción entrenada con entropía cruzada (clases o bins)"),
    ("predictor puntual/unimodal (o reducido a media/argmax)",
     "el predictor conserva varias alternativas (muestrea, ramifica o entrega la distribución)"),
    ("sin proyección del estado propagado",
     "el estado propagado se proyecta a un conjunto finito o reticular de estados válidos"),
    ("sin comparaciones exactas",
     "el algoritmo usa igualdad exacta (tabla, enumeración, caché o verificación)"),
]

# Ejemplos tomados del capítulo (codificación preliminar; se confirma en la Fase 2).
EJEMPLOS = {
    "000000": "Meyer: autoencoder denso; DreamerV2: z gaussiana; TD-MPC2",
    "100000": "Meyer: autoencoder esparso FTA; Garrido: acciones continuas con ruido o esparsidad",
    "001000": "Farebrother: valor por clasificación (HL-Gauss); DreamerV3: recompensa/valor two-hot",
    "000100": "MoP-JEPA: K cabezas con asignación dura; MAR: tokens continuos + difusión",
    "100010": "DCWM: latente discreto determinista con MSE",
    "101010": "DCWM: latente discreto determinista con clasificación",
    "101110": "DCWM: FSQ con vectores, clasificación y muestreo",
    "110010": "Mao et al.: tokens VQ extra a la entrada del ViT",
    "111110": "DreamerV2: z categórica; DCWM con one-hot; MAR: VQ + entropía cruzada",
    "111111": "VQ-VAE típico con prior categórica y uso exacto de códigos; Stochastic MuZero (locus: azar)",
}


def notas_especiales(b):
    """Construcciones para los grupos que parecen incoherentes (ver rubrica.md)."""
    c, g, l, m, r, i = b
    notas = []
    if g and not r:
        notas.append("one-hot blando: probabilidades sobre K indicadores sin elegir vértice")
    if i and not r:
        notas.append("identidad sobre una clave discreta auxiliar; el estado propagado sigue continuo")
    if r and not c:
        notas.append("redondeo a retícula no acotada o muy fina: margen sin cuello de botella")
    if l and not r and not g:
        notas.append("solo el objetivo se discretiza (HL-Gauss/two-hot)")
    return notas


def main():
    salida = Path(__file__).with_name("vertices.csv")
    filas = []
    for bits_t in product((0, 1), repeat=6):
        bits = "".join(map(str, bits_t))
        activas = [f"{k + 1} {PIEZAS[k]}" for k in range(6) if bits_t[k]]
        especiales = notas_especiales(bits_t)
        dudoso = any(s.startswith(("one-hot blando", "identidad sobre", "redondeo a retícula"))
                     for s in especiales)
        construccion = "; ".join(FRAG[k][bits_t[k]] for k in range(6))
        filas.append({
            "bits": bits,
            "piezas_activas": " · ".join(activas) if activas else "ninguna (continuo puro)",
            "n_activas": sum(bits_t),
            "factibilidad": "factible",
            "equivalente_a": "",
            "justificacion": ("; ".join(especiales) if especiales
                              else "combinación directa de las definiciones"),
            "dudoso": "sí" if dudoso else "no",
            "construccion": construccion,
            "ejemplo_capitulo": EJEMPLOS.get(bits, ""),
        })
    with salida.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    n_dud = sum(f["dudoso"] == "sí" for f in filas)
    n_ej = sum(bool(f["ejemplo_capitulo"]) for f in filas)
    print(f"{len(filas)} vértices escritos en {salida}; {n_dud} dudosos; {n_ej} con ejemplo del capítulo")


if __name__ == "__main__":
    main()
