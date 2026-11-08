# Instrucciones para subagentes · Fase 1 (corpus)

Repositorio: `/home/user/compositional_hipercube`. Lee primero `CLAUDE.md` y `rubrica/rubrica.md`
(las definiciones de los 6 bits, la Regla 0 del *locus* y la Regla 0b de los *ejes*).

## Criterio de inclusión
Un paper entra (`incluido = sí`) si **reporta al menos una comparación numérica entre dos condiciones que la
rúbrica distingue en al menos un bit**, sobre el mismo locus (tabla, figura con números o texto con cifra).
Queda fuera (`no`) si solo compara contra baselines de arquitectura distinta sin aislar nada de lo discreto,
si no tiene experimentos, o si sus comparaciones no tocan ninguna pieza.
Caso especial: si las únicas comparaciones relevantes son de un **eje** (entorno con/sin azar, horizonte,
estimador del gradiente, tamaño) y no cambian bits, usa `incluido = eje` y explícalo.

## Cómo verificar (obligatorio)
- Descarga el PDF a `papers/<paper_id>.pdf` (`curl -sSL -o papers/<id>.pdf https://arxiv.org/pdf/<arxiv_id>`)
  y conviértelo con `pdftotext -layout papers/<id>.pdf papers/<id>.txt`. Si ya existe, no lo bajes de nuevo.
  Revisa también el apéndice. Busca en el .txt con grep (ablation, one-hot, continuous, discrete, quantiz,
  cross-entropy, MSE, regression, categorical, mixture, …) en vez de leerlo entero.
- Nunca inventes cifras ni ubicaciones. Si no encuentras la comparación en el texto, el paper no entra (o queda `dudoso`).
- No intentes eludir bloqueos (no cambies user-agent, no uses proxies). Si un PDF no se puede bajar, `incluido = sin_texto`.
- `paper_id`: apellido del primer autor + año + palabra clave opcional, en minúsculas (p. ej. `meyer2024`).

## Salida
1. `corpus/parcial/<grupo>.csv` con columnas exactas:
   `paper_id,titulo,año,enlace,dominio,incluido,motivo,piezas,ubicacion`
   - `incluido`: `sí`, `no`, `eje`, `dudoso` o `sin_texto`.
   - `motivo`: una frase (por qué entra o no).
   - `piezas`: los bits que cambian en las comparaciones encontradas, p. ej. `2;3` (vacío si no entra).
   - `ubicacion`: dónde está al menos una comparación (p. ej. `Tabla 3; Apéndice C.2`).
   Usa comillas CSV cuando un campo tenga comas.
2. `logs/parcial/<grupo>.md`: una fila por búsqueda en formato
   `| 2026-11-08 | 1 | <consulta o fuente> | <resultado breve> | sí/no |`
3. Al orquestador devuelve **solo 1–2 líneas**: cuántos revisaste, cuántos entran. Nada de contenido de papers.

## Semántica de Semantic Scholar
`https://api.semanticscholar.org/graph/v1/paper/arXiv:<id>/citations?fields=title,year,externalIds&limit=100`
(o `/references`). Responde 429 a menudo: espera 5–10 s y reintenta pocas veces; si sigue fallando, usa WebSearch.
