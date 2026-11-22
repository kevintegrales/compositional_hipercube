# Instrucciones para subagentes · Fase 1 SV (corpus)

Repositorio: `/home/user/compositional_hipercube`. Lee primero `CLAUDE.md`, `sueno_vigilia/rubrica_sv.md`
(sobre todo la sección 0, «Qué es un algoritmo SV», B2 y B4) y `rubrica/rubrica.md` (los 6 bits; basta una
lectura rápida de los encabezados «Bit = 1 / Bit = 0»).

Meta: **20–30 candidatos revisados por grupo** (más si el grupo es rico), de los cuales esperamos que entre
la mitad. Calidad antes que cantidad: nunca anotes un paper que no verificaste en su texto.

## Criterios
Para cada candidato decide tres cosas:
- `sv`: `sí`, `frontera` o `no`, según la sección 0 de la rúbrica (vigilia + sueño; el replay real cuenta solo
  si el paper lo presenta como sueño, consolidación tipo sueño, dreaming o wake-sleep).
- `incluido_b`: `sí` si reporta al menos una **comparación numérica** (tabla, figura con números impresos, o
  texto con cifra) que cambia alguna dimensión del sueño D0–D8 o la fidelidad (`eje_b = sueño`); `figura` si
  la comparación existe pero solo en una figura sin números; `vigilia_o_sistema` si solo compara la vigilia o
  sistemas distintos; `no` si no compara nada del sueño.
- `incluido_a`: `sí` si alguna comparación cambia al menos uno de los 6 bits sobre el mismo locus; `eje` si
  solo cambia un eje (Regla 0b); `no`.

Un paper **entra** (`incluido = sí`) si `sv ∈ {sí, frontera}` y (`incluido_b ∈ {sí, figura}` o `incluido_a = sí`).
Si `sv = sí` pero no tiene ninguna comparación, `incluido = sin_comparacion` (se conserva: sirve para describir
el diseño, no como evidencia).

## Cómo verificar (obligatorio)
- PDF: `mkdir -p papers && curl -sSL -o papers/<id>.pdf https://arxiv.org/pdf/<arxiv_id>` y
  `pdftotext -layout papers/<id>.pdf papers/<id>.txt`. Si ya existe, no lo bajes. Comprueba que el archivo es
  un PDF (`file papers/<id>.pdf`); si es HTML de error, bórralo.
- Fuentes de red que funcionan: arxiv.org (PDFs), proceedings.neurips.cc, papers.nips.cc,
  proceedings.mlr.press, jmlr.org, aclanthology.org, ojs.aaai.org, elifesciences.org, pmc.ncbi.nlm.nih.gov,
  api.crossref.org (búsqueda: `https://api.crossref.org/works?query=...&rows=20`), WebSearch.
- Limitadas: api.openalex.org (cuota diaria compartida casi agotada: úsala poco; para citas,
  `https://api.openalex.org/works?filter=cites:<W-id>&per-page=50`; si responde «Rate limit», pasa a
  WebSearch), api.semanticscholar.org (429 frecuente: 1–2 intentos con 10 s de espera, no más).
- Bloqueadas: export.arxiv.org, api.openreview.net (y PDFs de openreview), nature.com, dblp. No intentes
  eludir bloqueos (ni user-agent, ni proxies, ni espejos). Si no hay texto accesible: `incluido = sin_texto`.
- Busca en el .txt con grep (`sleep`, `dream`, `wake`, `fantas`, `imagin`, `replay`, `consolidat`,
  `ablat`, `without`, `horizon`, `ratio`, `Table`, `Figure`, y para los bits: `discrete`, `categorical`,
  `one-hot`, `quantiz`, `cross-entropy`). Revisa el apéndice.
- Nunca inventes cifras, ubicaciones ni identificadores.
- `paper_id`: apellido del primer autor + año + palabra clave, minúsculas (p. ej. `tadros2022src`).
- Antes de agregar un candidato, revisa que no esté ya en `corpus/corpus.csv` (corpus general) ni en
  `sueno_vigilia/corpus/parcial/*.csv` de otros grupos (`grep -il <palabra> ...`). Si está en el corpus
  general, anótalo igual con `ya_en_corpus_general` en `motivo` (no hace falta re-verificar los bits).

## Salida
1. `sueno_vigilia/corpus/parcial/<grupo>.csv`, columnas exactas:
   `paper_id,titulo,año,enlace,dominio,nivel,sv,incluido,incluido_a,incluido_b,motivo,dimensiones,piezas,ubicacion,grupo,pdf_local`
   - `nivel`: `nucleo`, `imaginacion`, `replay_generado`, `replay_real`, `frontera` o vacío si `sv = no`.
   - `dominio`: `rl`, `composicional`, `percepcion`, `continuo`, `lenguaje`, `neuro` o `mixto`.
   - `motivo`: una frase.
   - `dimensiones`: dimensiones del sueño que cambian sus comparaciones, p. ej. `D0;D1;D8`.
   - `piezas`: bits que cambian, p. ej. `1;5`.
   - `ubicacion`: dónde está al menos una comparación (`Tabla 3; Figura 4`).
   - `pdf_local`: `sí` / `no`. Usa comillas CSV si un campo tiene comas.
2. `sueno_vigilia/corpus/parcial/<grupo>_log.md`: una fila por búsqueda,
   `| 2026-11-22 | SV-1 | <consulta o fuente> | <resultado breve> | sí/no |`. No edites `logs/busquedas.md`.
3. Devuelve al orquestador **solo 1–2 líneas**: cuántos revisaste, cuántos entran y el hallazgo más útil.
