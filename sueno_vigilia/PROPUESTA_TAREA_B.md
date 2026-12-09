# Tarea B · ¿Cuándo conviene soñar? Propuesta de experimento

**Estado: propuesta.** La Tarea B no forma parte de los resultados del informe final («¿Ayuda realmente
discretizar?»), que solo usa la Tarea A: el paquete de seis piezas aplicado al sueño-vigilia, en la sección 3.3.
Este documento deja la Tarea B como una propuesta de experimento. Reúne la pregunta, el método ya diseñado, lo
que mostró un piloto con el corpus de sueño-vigilia y los experimentos que ese piloto sugiere. Las cifras del
piloto son **preliminares** y no deben citarse como resultados.

## Pregunta

Los algoritmos de sueño-vigilia alternan dos fases. En la vigilia, el sistema aprende de datos externos. En el
sueño, entrena algún componente con datos generados por él mismo o con experiencias guardadas. La literatura
reporta que soñar ayuda. La pregunta de la Tarea B es **qué parte del sueño ayuda, a quién y en qué
circunstancias**, tanto en aprendizaje por refuerzo como en aprendizaje composicional (DreamCoder y sistemas
afines).

## Método diseñado

El método completo está en [`rubrica_sv.md`](rubrica_sv.md) (sección «Tarea B») y en [`plan.md`](plan.md).

1. **Roles fijos.** Todo algoritmo de sueño-vigilia tiene una fuente, un sueño, un aprendiz, una vigilia y un
   ciclo. Se codifica la función de cada parte y no el objeto que la implementa, así que la misma decisión se
   codifica igual en Helmholtz (latente binario) que en DreamCoder (programa).
2. **Dimensiones del sueño.**

   | Dimensión | Qué decide |
   |---|---|
   | D0 | Si hay sueño. |
   | D1 | De dónde sale lo soñado: generado, real guardado, ruido o mezcla. |
   | D2 | Desde dónde parte cada sueño (ancla). |
   | D3 | La función del aprendiz: percibir, actuar, recordar, incorporar, generar o anticipar. |
   | D4 | La señal con que se entrena sobre el sueño. |
   | D5 | Si el modelo se reestructura en el ciclo. |
   | D6 | La longitud del sueño y su cierre. |
   | D7 | Si se filtran los sueños (curación). |
   | D8 | Dosis y frecuencia, registradas como series. |

   La fidelidad del generador también se registra como serie.
3. **Configuraciones contexto–mecanismo–resultado (CMO).** Cada comparación publicada se registra con su contexto
   (dominio, presupuesto, no estacionariedad, azar, horizonte), el mecanismo que el artículo declara y el
   resultado con cifra y ubicación. La base metodológica es la síntesis realista (estándares RAMESES).
4. **Mapa de brechas.** Cada par de valores de una dimensión es un arco. Contar los arcos con ablaciones limpias
   muestra qué se ha aislado, igual que las aristas del hipercubo en la Tarea A.

## Piloto realizado (preliminar)

Con los 100 artículos incluidos del corpus de sueño-vigilia (`corpus/corpus_sv.csv`), más `bornschein2015rws`, extraído en la calibración (101 en total), se extrajeron las filas
CMO, se construyó el mapa con `cruce/construir_b.py` y se generaron las fichas `fichas/D0.md`–`D8.md`. El script
`verificacion/verificar_auto.py` verificó las cifras contra los textos. Subagentes independientes revisaron el criterio solo en
las 123 filas de sueño calificadas «establecido», y se rebajaron 12.

| Observación del piloto | Cifra | Fuente |
|---|---|---|
| Filas CMO | 1167, 900 de ellas del sueño | `cruce/cmo.csv` |
| Arcos posibles, con comparaciones y revisados (con ablación limpia) | 78, 23 y 7 | `cruce/aristas_b.csv` |
| D0, sin sueño frente a con sueño | 341 comparaciones: 272 a favor del sueño, 28 en contra y 41 empates o mixtas; 26 limpias | `fichas/D0.md` |
| D0, actualizaciones no igualadas | 279 de las 341 filas CMO del arco llevan el confusor `actualizaciones_no_igualadas` | `cruce/cmo.csv` |
| D1, sueño generado frente a real guardado | 42 comparaciones: 14 a favor de lo generado, 18 de lo real y 10 empates o mixtas; 7 limpias | `fichas/D1.md` |
| D7, filtrar los sueños frente a no filtrar | 33 comparaciones: 26 a favor de filtrar, 3 en contra y 4 empates o mixtas; 2 limpias | `fichas/D7.md` |
| D3, función del aprendiz | Ninguna comparación | `fichas/D3.md` |
| Filas que cambian algo del sueño fuera de D0–D8 | 290, de 64 papers | `fichas/sin_dimension.md` |

**Lectura (conjetura).** El piloto repite el patrón de la Tarea A: soñar casi siempre gana, pero la variante con
sueño suele recibir también más actualizaciones, así que el efecto del sueño se mezcla con el del cómputo. Nadie ha
probado el mismo sueño entrenando aprendices distintos (D3). Y la comparación entre sueños generados y reales
apunta a la fidelidad del generador como variable central.

## Experimentos propuestos (conjetura)

Todos siguen las reglas del proyecto. Las predicciones se preregistran antes de correr. Cada celda lleva al menos
5 semillas e intervalos por bootstrap. Las variantes comparten datos, presupuesto de actualizaciones, búsqueda de
hiperparámetros y número aproximado de parámetros. Se usan dominios pequeños: un mundo de cuadrículas o control
continuo simple para refuerzo, y Omniglot o tareas de listas para síntesis de programas.

1. **E1 · Sueño con cómputo igualado (D0).** Comparar con sueño frente a sin sueño, dando a la variante sin
   sueño el mismo número de actualizaciones (por ejemplo, más pasos sobre los datos reales). Responde si la ventaja
   del sueño sobrevive cuando se descuenta el cómputo extra.
2. **E2 · Fuente y fidelidad (D1 × fidelidad).** Comparar el sueño generado con el replay de datos reales
   guardados, variando la calidad del generador: puntos de control con distinto entrenamiento o distintas
   temperaturas. Predicción: lo generado gana a lo real solo por encima de cierta fidelidad o cuando la memoria
   real es pequeña.
3. **E3 · Función del aprendiz (D3, la brecha).** Con los mismos sueños, entrenar aprendices distintos: el
   reconocimiento (percibir), la política o el valor (actuar) o el propio generador (generar). Es el arco que el
   piloto no encontró en ningún artículo.
4. **E4 · Identidad exacta en el sueño (puente con la Tarea A).** El sueño-vigilia memorizado (Hewitt et al., 2020)
   mejora al reponderado, pero cambia dos cosas: guarda programas deduplicados por igualdad exacta y además
   cambia qué datos ve el reconocimiento. Proponemos tres brazos con el mismo tamaño de memoria y el mismo número
   de actualizaciones:
   - sin memoria (sueño-vigilia reponderado);
   - memoria deduplicada por similitud (umbral sobre una representación continua);
   - memoria deduplicada por igualdad exacta.

   La diferencia entre los dos últimos aislaría la pieza 6.

## Qué faltaría para cerrar la revisión de la Tarea B

- Revisar el criterio de las filas «sugerido» y de los 31 casos frontera, no solo de las «establecido».
- Decidir si los grupos de filas sin dimensión se convierten en dimensiones nuevas (`fichas/sin_dimension.md`).
  Los candidatos son la arquitectura del generador, qué se elige soñar, el estimador del valor, la corrección de
  lo soñado, la regla sináptica, el espacio del replay y el tipo de etiqueta.
- Redactar las proposiciones contexto–mecanismo–resultado («cuándo conviene soñar») con su etiqueta de certeza:
  `establecido` solo si las respalda un arco revisado.
