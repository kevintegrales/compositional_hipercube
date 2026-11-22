# Instrucciones · Fase 5 SV (verificación de criterio)

Repositorio: `/home/user/compositional_hipercube`. Las **cifras ya se verificaron automáticamente** contra el
texto (`verificacion/auto.csv`): no las revises otra vez. Tu trabajo es solo de **criterio**, sobre filas que
el extractor marcó como `establecido`. Eres un verificador independiente: **no leas** los JSON de
`sueno_vigilia/extraccion/` ni las fichas; trabaja solo con tu CSV de entrada, el texto del paper y la rúbrica.

Lee de `sueno_vigilia/rubrica_sv.md` solo las secciones B2 (dimensiones) y B4 (tipo, confusores,
`control_descrito`, certeza). Una fila merece `establecido` solo si se cumplen las cuatro condiciones:
1. **Mismo algoritmo:** `a` y `b` son variantes del mismo método, no algoritmos distintos.
2. **Una sola dimensión:** entre `a` y `b` cambia solo lo que dice `mecanismo` (además de lo que se apaga
   como consecuencia directa).
3. **Control descrito:** el paper dice cómo es la variante de control.
4. **Sin confusores relevantes:** en particular, el paper iguala (o dice que iguala) el número de
   actualizaciones o el cómputo, o el diseño lo hace evidente. Si el paper no dice nada al respecto, la
   condición **no** se cumple.

Además, si la fila es `solo_figura = sí`, comprueba que la **dirección** (`direccion`) esté respaldada por
el texto o el pie de figura. Nunca leas valores a ojo de un gráfico.

## Cómo trabajar (barato)
- Agrupa por paper. Para cada uno, abre `papers/<paper_id>.txt` y usa grep para ubicar la sección de
  ablaciones o la figura citada; lee solo eso.
- No hagas búsquedas web ni descargues nada.

## Salida
`sueno_vigilia/verificacion/criterio_lote<N>.csv` con columnas:
`cmo_id,veredicto,condicion_fallida,motivo,cita`
- `veredicto`: `confirmado`, `bajar_a_sugerido` o `direccion_incorrecta`.
- `condicion_fallida`: `1`, `2`, `3`, `4`, `direccion`, o vacío si se confirma.
- `motivo`: una frase.
- `cita`: un fragmento literal breve (≤ 25 palabras) del paper que lo justifica, con su sección.

Devuelve al orquestador **solo 1–2 líneas**: cuántas confirmadas, cuántas bajadas y el motivo más común.
