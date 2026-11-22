# Calibración · bornschein2015rws (Reweighted Wake-Sleep, arXiv 1406.2751v4, ICLR 2015)

Extracción: `sueno_vigilia/extraccion/bornschein2015rws.json` (5 condiciones, 8 comparaciones Tarea A, 5 variantes, 9 filas CMO). Pasa `extraccion/validar.py`.

## Contraste con las codificaciones preliminares

- **Confirmo** la fila «Wake-sleep / Helmholtz»: nivel `nucleo`, generador = red generativa p, aprendiz = red de reconocimiento q, D1 `libre`, D2 `percibir`, D3 `causa_conocida` (la fantasía (x',h') trae su h exacto, Ec. 5, Sec. 2.3), D4 `no`, D5 `un_paso` (Sec. 2.1, Alg. 1).
- **Corrijo/matizo:** en RWS el sueño es **opcional** (Alg. 1: «Optionally, sleep phase update of q»). Hay variantes con y sin sueño dentro del mismo algoritmo, así que `D0` sí varía dentro del paper.
- **Bits (Tarea A):** `111110`, locus `estado` (latentes binarias estocásticas, Sec. 2.1 y 3). Todas las condiciones caen en el mismo vértice. Las comparaciones wake/sleep/ambas tienen distancia 0.
- **D6 no se puede codificar:** Alg. 1 no dice cuántas fantasías se usan por iteración.

## Problemas de la rúbrica

1. **La actualización wake de q no tiene sitio.** Cita: Ec. 4, Sec. 2.3 («maximize L_q under x ~ D, h ~ p(h|x)»). Es una actualización de q con x real y un h que genera el propio modelo. Opciones: (a) vigilia, D0 = no; (b) sueño `anclado_real` (h es un latente inferido de un dato real, como en Dreamer). Elegí (a), como pide el encargo y porque no se genera ninguna observación, pero la definición de SV («datos generados por el propio modelo») admite (b). Hace falta una regla que lo decida.
2. **Falta un valor de D3 para la etiqueta del wake.** El objetivo de q en wake son muestras de q reponderadas por importancia (Ec. 4). No es `causa_conocida`, ni `critico`, ni `maestro`, ni `sin_etiqueta`. Dejé D3 en `na` para esa variante.
3. **El sueño no es el único cambio de «con sueño» a «sin sueño».** En `rws_sleep` frente a `rws_wake` (Sec. 4.1) cambian D0 y la fuente de datos de q a la vez. Lo registré como `ablacion_multiple`. La rúbrica define `ablacion` por «una dimensión», pero esta resulta no ser separable en dimensiones.
4. **Faltan dimensiones para «qué actualiza la vigilia».** Añadir o quitar la actualización wake de q (m1 y m5) no cambia ninguna D. Dejé `mecanismo` con «ninguna D cambia». Según B5.4 estos contrastes no generan aristas, aunque son la comparación central del paper.
5. **K (muestras de inferencia) no es D6.** Cita: Alg. 1 y Fig. 1A. K es el número de muestras de q con datos reales, no de fantasías. Opciones: D6, confusor, dimensión nueva. Elegí «ninguna D cambia» y lo traté como confusor (m6 a m9). Con eso, wake-sleep frente a RWS (Tabla 1) mezcla K y q-update, y la columna wake-sleep no declara su procedencia (el pie solo cita a Mnih y Gregor para la 3ª columna).
6. **`ablacion` y `establecido` con confusor de actualizaciones.** Agregar el sueño añade una actualización de q por iteración (m2). La rúbrica dice que va como confusor, pero no dice si basta para bajar a `sugerido`. Elegí `sugerido`. Además hay un solo valor por condición, sin intervalo (el «±0.40» de la Tabla 2 se dice solo de las estimaciones RWS de MNIST), y la tasa de aprendizaje se eligió por validación en cada condición (Sec. 4.1).
7. **Ejes de la Regla 0b insuficientes.** Para wake/sleep/ambas usé `eje = estimador`, que la rúbrica restringe a «solo cómo pasa el gradiente». No cubre cambiar la fuente de datos de q ni la arquitectura de q (SBN frente a NADE, Tabla 1, que mejora 103.1 → 95.0 en SBN 200). Necesita un eje `entrenamiento` o `arquitectura`.
8. **Bits 1 a 4 con latentes Bernoulli.** Con K = 2 por unidad: bit 2 (one-hot y vector no se distinguen), bit 3 (¿log-verosimilitud Bernoulli factorizada es CE sobre «conjunto finito de clases»?), bit 4 con K = 1 (una sola muestra: ¿se «conservan alternativas»?) y bit 1 (cuello por construcción, sin que el paper lo presente como control). Codifiqué `111110` con las dudas anotadas; otro codificador podría dar `101110` o `?` en bits 2 y 4.

## Contrastes útiles para la Tarea B

| id CMO | dimensión | tipo |
|---|---|---|
| bornschein2015rws_m2 | D0 no → sí (sueño sobre q ya entrenado en wake) | ablacion (confusor: actualizaciones) |
| bornschein2015rws_m3 | D0 sí → no con cambio de fuente de datos | ablacion_multiple |
| bornschein2015rws_m4 | D0 sí → no (q sin entrenar) | ablacion_multiple |
| bornschein2015rws_m1, m5 | ninguna D (actualización wake de q) | ablacion, sin arista |
| bornschein2015rws_m6 a m9 | ninguna D (K y q-update) | ablacion_multiple; m9 solo figura |

## Log

| 2026-11-22 | SV-0 | https://arxiv.org/pdf/1406.2751 (curl a papers/bornschein2015rws.pdf) | PDF v4 descargado | sí |
| 2026-11-22 | SV-0 | pdftotext -layout papers/bornschein2015rws.pdf | texto extraído, 783 líneas; grep de ablat/sleep/Table/Figure | sí |
