# Calibración SV-0 · bazhenov2026src (arXiv 2606.08447, SRC tras varias tareas)

Extracción: `sueno_vigilia/extraccion/bazhenov2026src.json` (5 filas CMO: 2 `ablacion`, 2 `ablacion_multiple`, 1 `afirmacion`).
Pista de identificador: el SRC original es Tadros et al. 2022, *Nature Communications* 13(1):7742 (referencias del paper; sin DOI en el texto).
También cita Kubo, Delanois, Bazhenov 2025, arXiv:2508.14081 (SRC en equilibrium propagation), candidato para el corpus.

## Contraste con las codificaciones preliminares

La rúbrica no trae fila preliminar para SRC, así que no hay nada que confirmar ni corregir fila a fila. Sí se contrasta con el patrón general:
- El paper contradice la suposición implícita de la tabla de que el generador produce los sueños desde un modelo aprendido. En SRC el generador y el aprendiz son la misma red; lo que cambia es que la entrada del sueño es ruido de Poisson (Algorithm, párrafo de SRC).
- Nivel codificado: `frontera` (ninguno de los cuatro niveles encaja).
- Tarea A: ANN `000000` (vigilia) y SNN durante SRC `?00010` (sueño). Heaviside con propagación de 0/1 da bit 5 = 1; bits 3 y 4 son `na` (no hay predicción ni pérdida).
- La comparación ANN frente a SRC cambia fase y algoritmo completo, no una pieza del locus, así que `comparaciones = []`.

## Problemas de la rúbrica

1. **La definición de SV no decide el caso.** La entrada del sueño son trenes de Poisson «reflective of input pixel averages» (Algorithm). No sale de un modelo aprendido, y la sección 0 excluye «ruido fijo». Pero la red sí genera la actividad de espigas que consume la regla de aprendizaje. Además, el reescalado de pesos usa la activación máxima observada en el set de entrenamiento (Algorithm), lo que roza «el sueño no pide datos externos nuevos». Opciones: no SV, o SV con `frontera`. Elegí `frontera`, para no perder un caso que el paper presenta como sueño. Falta una regla para «actividad generada por la red a partir de ruido o estadísticas».
2. **D1 no tiene valor.** El sueño parte de promedios de píxeles de los datos reales, sin ejemplo concreto ni etiqueta. No es `libre` (usa datos reales), ni `condicionado` (sin clase), ni `anclado_real` (sin ejemplo). Elegí `?` y propongo `estadistico` («parte de una estadística agregada de los datos reales»). Tampoco queda claro de qué tareas se calculan esos promedios; el paper no lo dice (si incluyera las tareas viejas, sería filtración de datos).
3. **D3 asume que existe un objetivo.** SRC usa una regla Hebbiana local: sube el peso si pre y post se activan, lo baja si solo se activa el post (Algorithm). No hay pérdida, etiqueta ni verosimilitud. Opciones: `sin_etiqueta` o `na`. Elegí `sin_etiqueta` por cercanía (aprendizaje no supervisado), pero `na` ya significa «no hay sueño». Se necesita un valor como `regla_local`.
4. **El número de tareas antes del sueño no tiene casilla.** «Sleep introduced only after the final task» y N = 2..5 (Algorithm, Figura 2). Opciones: D6 (dosis), ciclo, o contexto. Elegí registrarlo en `ciclo` y en D6 como «1 episodio SRC tras N tareas», pero variar N también cambia el número de tareas promediadas y la dificultad. Por eso lo marqué `ablacion_multiple` / `sugerido`. Falta un rasgo de contexto (`n_tareas`, frecuencia de consolidación) y decidir si D6 mide cuánto se sueña o con qué frecuencia.
5. **D6 y D5 no se pueden llenar con este paper.** Los pasos de SRC, la duración de los trenes y los umbrales se remiten a Tadros et al. 2022 («multiple steps of this unsupervised learning»). Quedan `?` con razón. La rúbrica debería permitir `ver_paper_original` o exigir leer el original al codificar.
6. **Tarea A: locus y K=2.** La conversión a SNN vuelve binaria la activación (Heaviside), pero se despliega en pasos de tiempo con tasas de disparo. Dudo si bit 1 = 1 (1 bit por unidad) o 0 (no es un control de capacidad deliberado, es compatibilidad con SNN). Elegí `?`. Bit 2 con K=2 queda 0 según la forma de entrega, anotado como pide la rúbrica. Además el mismo locus es continuo en vigilia y binario en sueño; `fase` lo describe, pero no hay regla de si son una o dos condiciones comparables.
7. **D4 con reglas locales.** Las sinapsis mayormente se debilitan (Results, Figura 3: «vast number of synapses with weight deltas less than 0»), lo que podría leerse como «consolidación que reorganiza la memoria». La rúbrica solo excluye el gradiente. Elegí `no`: no hay piezas reutilizables identificables. Falta decir si una poda o supresión Hebbiana cuenta.
8. **«Solo figura» frente a cifras impresas.** La Figura 1 imprime los números dentro de la matriz (p. ej. 0.20 y 0.53), mientras que la Figura 2 no. La rúbrica solo habla de no leer valores a ojo. Copié las cifras impresas con `solo_figura = false`. Conviene aclararlo. Además, el texto dice que el orden de tareas no afecta el promedio, pero la Figura 1 da 0.53 y 0.43, y no se declara si la figura es una corrida o un promedio (Results).

## Contrastes del paper útiles para la Tarea B

| id CMO | dimensión | tipo |
|---|---|---|
| bazhenov2026src_m1 | D0 no → sí (MNIST, 5 tareas, Fig. 1 arriba; 0.20 → 0.53) | ablacion |
| bazhenov2026src_m2 | D0 no → sí (MNIST, orden cambiado, Fig. 1 abajo; 0.19 → 0.43) | ablacion |
| bazhenov2026src_m3 | D6 (N tareas antes de SRC, MNIST/FMNIST, Fig. 2, solo figura) | ablacion_multiple |
| bazhenov2026src_m4 | D6 (N = 2 → 3, CIFAR-10, Fig. 2, solo figura) | ablacion_multiple |
| bazhenov2026src_m5 | interferencia entre tareas (Conclusions) | afirmacion |

## Log

| 2026-11-22 | SV-0 | papers/bazhenov2026src.txt (ya existía, sin descarga) | lectura completa del paper, 4 páginas | sí |
| 2026-11-22 | SV-0 | grep de ablat/replay/Figure/ratio sobre el texto | no hay ablaciones distintas de SRC sí/no ni de N tareas | sí |
