# Instrucciones para subagentes · Fase 2 SV (extracción)

Repositorio: `/home/user/compositional_hipercube`. Lee primero `CLAUDE.md`, **`sueno_vigilia/rubrica_sv.md`
completa (v2)**, `rubrica/rubrica.md` completa y `extraccion/instrucciones_fase2.md` (formato de la Tarea A y
reglas de los campos, que siguen vigentes). Las rúbricas mandan sobre tu intuición.

## Qué hacer
1. Lee el paper en `papers/<paper_id>.txt`. Si no existe, bájalo como dice `sueno_vigilia/corpus/instrucciones_fase1.md`.
   No te quedes con el resumen: las ablaciones suelen estar en el apéndice. Usa grep y lee las secciones relevantes.
2. **Tarea A.** Codifica las condiciones con los 6 bits y el campo `fase`, y registra las comparaciones con
   el formato de `extraccion/instrucciones_fase2.md`.
   - Si existe `extraccion/<paper_id>.json` (corpus general), **copia** sus `condiciones` y `comparaciones` tal
     cual, agrega `fase` (y `rol_locus` si es claro) a cada condición, y no re-extraigas la Tarea A.
   - Si el paper no tiene ninguna comparación de bits, deja `comparaciones: []`. Las condiciones son igual útiles
     para describir el diseño (qué vértice ocupa el sueño).
3. **Tarea B.** Llena el bloque `sv` (roles, variantes con sus sueños y dimensiones D0–D8, filas CMO) según B1–B5.
   - Una variante por condición experimental que aparece en alguna fila CMO, más la variante principal.
   - Cada fila CMO lleva cifra y ubicación exacta, o `solo figura`. Nunca leas valores a ojo de un gráfico.
   - Copia la explicación del paper de por qué funciona en `mecanismo_declarado`, con su ubicación.
   - Cambios de la vigilia o entre sistemas: `eje_b = vigilia` o `sistema`. Se registran igual.
   - Si un cambio del sueño no cabe en ninguna dimensión: `mecanismo: ["sin_dimension: <descripción>"]`.
   - Máximo ~20 filas CMO; si hay muchas tareas, usa la fila agregada (media, IQM) si existe, o hasta 4 tareas
     representativas, y dilo en `nota`.
4. Si existe `sueno_vigilia/extraccion/<paper_id>.json` de la calibración (formato v1), léelo junto con
   `sueno_vigilia/calibracion/<paper_id>.md` y **recodifícalo con la v2**: reutiliza cifras y ubicaciones ya
   verificadas, corrige las dimensiones según la v2 y sobrescribe el archivo.

## Validación y salida
- `python3 sueno_vigilia/validar.py sueno_vigilia/extraccion/<paper_id>.json` hasta que diga OK.
- Escribe **solo** `sueno_vigilia/extraccion/<paper_id>.json`. Nunca escribas en `extraccion/` (corpus general,
  solo lectura) ni guardes borradores fuera de `/tmp`. No modifiques otros archivos. No hagas búsquedas web, salvo para bajar el PDF.
- Devuelve al orquestador **solo 1–2 líneas**: número de condiciones, comparaciones (A) y filas CMO (B), y la
  duda más importante.
