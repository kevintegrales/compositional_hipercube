"""Vuelve a bajar los textos de los papers del corpus SV a papers/<paper_id>.txt (papers/ no se sube a git).
Fuentes: arXiv (PDF + pdftotext) y Europe PMC (XML de texto completo) para los que no están en arXiv.
No elude bloqueos: si una fuente falla, lo informa y sigue. Uso (desde la raíz):
    python3 sueno_vigilia/bajar_textos.py            # solo los que faltan
    python3 sueno_vigilia/bajar_textos.py <id> ...   # solo esos
Requiere curl y pdftotext (poppler-utils)."""
import csv
import re
import subprocess
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
PAPERS = RAIZ / "papers"
ARXIV = re.compile(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})")
PMC = re.compile(r"PMC\d+")


def bajar(pid, enlace):
    PAPERS.mkdir(exist_ok=True)
    txt = PAPERS / f"{pid}.txt"
    if txt.exists() and txt.stat().st_size > 5000:
        return "ya estaba"
    m = ARXIV.search(enlace)
    if m:
        pdf = PAPERS / f"{pid}.pdf"
        subprocess.run(["curl", "-sSL", "-o", str(pdf), f"https://arxiv.org/pdf/{m.group(1)}"], check=False)
        if pdf.exists() and pdf.read_bytes()[:4] == b"%PDF":
            subprocess.run(["pdftotext", "-layout", str(pdf), str(txt)], check=False)
            return "arXiv"
        pdf.unlink(missing_ok=True)
    p = PMC.search(enlace)
    if p:
        url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{p.group(0)}/fullTextXML"
        for _ in range(3):
            r = subprocess.run(["curl", "-sS", url], capture_output=True, text=True)
            if r.returncode == 0 and "<article" in r.stdout:
                limpio = re.sub(r"<[^>]+>", " ", r.stdout)
                txt.write_text(re.sub(r"[ \t]+", " ", limpio), encoding="utf-8")
                return "Europe PMC"
            time.sleep(5)
    return "SIN TEXTO (revisar el enlace a mano)"


def main():
    ids = set(sys.argv[1:])
    filas = list(csv.DictReader(open(RAIZ / "sueno_vigilia" / "corpus" / "corpus_sv.csv", encoding="utf-8")))
    for r in filas:
        if r["incluido"] != "sí" or (ids and r["paper_id"] not in ids):
            continue
        print(f"{r['paper_id']}: {bajar(r['paper_id'], r['enlace'])}", flush=True)


if __name__ == "__main__":
    main()
