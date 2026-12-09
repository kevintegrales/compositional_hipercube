# CLAUDE.md — Proyecto «El hipercubo del paquete»

Encargo completo: `docs/tarea1_hipercubo.pdf`. Fuente de definiciones y evidencia: `docs/main.pdf`
(capítulo «¿Qué gana y qué pierde un modelo al discretizar?»). Ante dudas de interpretación, manda el capítulo.

## Idea
Discretizar = paquete de 6 piezas (bits): 1 Capacidad, 2 Geometría (one-hot), 3 Pérdida (CE),
4 Modos, 5 Redondeo, 6 Identidad exacta. Una condición experimental es un vértice de {0,1}^6.
Los papers evalúan **contrastes** (pares de vértices), no vértices. Distancia de Hamming 1 sin
confusores = ablación limpia. Las definiciones operativas de cada bit están en `rubrica/rubrica.md`
y **mandan sobre cualquier intuición**; si hace falta una decisión de criterio, se escribe ahí, no en el código.

## Reglas no negociables
- Nunca inventar referencias, cifras ni tablas. Toda afirmación sobre un paper lleva identificador
  (arXiv/DOI/venue) y ubicación exacta (tabla, figura o sección). Sin ubicación, no entra.
- «No encontrado» es una respuesta válida. Un vértice vacío honesto vale más que uno dudoso.
- Etiquetas de certeza del capítulo: **establecido** (experimento controlado), **sugerido**
  (evidencia indirecta), **conjetura** (propuesta nuestra). Todo «vale la pena» es conjetura.
- Registrar cada búsqueda en `logs/busquedas.md` (consulta, fecha, resultado útil o no).
- Un subagente por unidad (un paper en Fase 2, un vértice en Fase 4). Cada subagente escribe su
  archivo y devuelve al orquestador solo 1–2 líneas. No acumular contenido de papers en el contexto principal.
- Commit al final de cada fase, con mensaje que diga qué fase se cerró.
- Petrache (2026) es un catálogo generado con IA: solo pista para encontrar papers, nunca fuente de cifras.
- Puntos de control (fases 0, 1, 3, 6): detenerse, resumir, explicar decisiones y esperar aprobación.

## Codificación
- Bits en orden 1..6, como string de 6 caracteres (`0`, `1` o `?`). `?` = el paper no permite decidir;
  la duda se explica en `dudas`. No adivinar.
- Valores numéricos copiados tal cual, con unidades e intervalos.
- `confusores`: lo que cambia además de las piezas (tamaño, estimador del gradiente, hiperparámetros, arquitectura).

## Estructura
`rubrica/` (rúbrica y 64 vértices) · `corpus/corpus.csv` · `extraccion/<paper_id>.json` ·
`hipercubo/construir.py` (determinista, sin LLM) · `fichas/<bits>.md` · `verificacion/verificacion.csv` ·
`logs/busquedas.md` · `informe.md` · `resumen.md`.

## Extensión «Sueño-Vigilia» (cerrada)
Tarea A en el informe final; Tarea B como propuesta de experimento (`sueno_vigilia/PROPUESTA_TAREA_B.md`).
Estado y cómo reconstruir: **`sueno_vigilia/ESTADO.md`** (leer primero). Rúbrica: `sueno_vigilia/rubrica_sv.md`.
Los textos de los papers no van en git: `python3 sueno_vigilia/bajar_textos.py` los vuelve a bajar a `papers/`.
