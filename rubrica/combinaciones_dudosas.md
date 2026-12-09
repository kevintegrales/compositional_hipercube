# Combinaciones que parecen imposibles de implementar

Generado por `hipercubo/listas.py`. Con la **lectura amplia** de la rúbrica (la aprobada en la Fase 0) ninguna de las 64 combinaciones es imposible: todas tienen al menos una construcción. Pero hay tres familias que a primera vista parecen contradictorias, y con la **lectura estricta** (exigir códigos duros que se propagan para tener geometría one-hot o identidad exacta) las familias A y B pasarían a «no definido».

## A. One-hot sin códigos (geometría 1, redondeo 0) — 16 vértices

**Por qué parece imposible.** ¿Cómo se entrega un one-hot si nunca se elige un código?

**Cómo se construye.** One-hot blando: se entrega el vector de probabilidades sobre K códigos sin elegir vértice (softmax o Gumbel-softmax a temperatura alta, capa de prototipos, SimNorm). Con la lectura estricta: **no definido**.

| Vértice | Piezas activas | Otras familias | Evidencia en el corpus |
|---|---|---|---|
| `010000` | 2 Geometría | — | con «?»: 6 papers |
| `010001` | 2 Geometría · 6 Identidad | B | ninguna |
| `010100` | 2 Geometría · 4 Modos | — | con «?»: 3 papers |
| `010101` | 2 Geometría · 4 Modos · 6 Identidad | B | ninguna |
| `011000` | 2 Geometría · 3 Pérdida | — | con «?»: 6 papers |
| `011001` | 2 Geometría · 3 Pérdida · 6 Identidad | B | ninguna |
| `011100` | 2 Geometría · 3 Pérdida · 4 Modos | — | con «?»: 6 papers |
| `011101` | 2 Geometría · 3 Pérdida · 4 Modos · 6 Identidad | B | ninguna |
| `110000` | 1 Capacidad · 2 Geometría | — | con «?»: 8 papers |
| `110001` | 1 Capacidad · 2 Geometría · 6 Identidad | B | con «?»: 1 papers |
| `110100` | 1 Capacidad · 2 Geometría · 4 Modos | — | con «?»: 5 papers |
| `110101` | 1 Capacidad · 2 Geometría · 4 Modos · 6 Identidad | B | con «?»: 1 papers |
| `111000` | 1 Capacidad · 2 Geometría · 3 Pérdida | — | con «?»: 8 papers |
| `111001` | 1 Capacidad · 2 Geometría · 3 Pérdida · 6 Identidad | B | con «?»: 1 papers |
| `111100` | 1 Capacidad · 2 Geometría · 3 Pérdida · 4 Modos | — | con «?»: 8 papers |
| `111101` | 1 Capacidad · 2 Geometría · 3 Pérdida · 4 Modos · 6 Identidad | B | con «?»: 1 papers |

## B. Identidad exacta sin redondeo (identidad 1, redondeo 0) — 16 vértices

**Por qué parece imposible.** ¿Cómo se compara por igualdad exacta un estado continuo?

**Cómo se construye.** Se compara una clave discreta auxiliar (hash, celda) mientras el estado que se propaga sigue continuo (conteo con SimHash, archivo de celdas de Go-Explore). Con la lectura estricta: **no definido**.

| Vértice | Piezas activas | Otras familias | Evidencia en el corpus |
|---|---|---|---|
| `000001` | 6 Identidad | — | con «?»: 1 papers |
| `000101` | 4 Modos · 6 Identidad | — | ninguna |
| `001001` | 3 Pérdida · 6 Identidad | — | ninguna |
| `001101` | 3 Pérdida · 4 Modos · 6 Identidad | — | ninguna |
| `010001` | 2 Geometría · 6 Identidad | A | ninguna |
| `010101` | 2 Geometría · 4 Modos · 6 Identidad | A | ninguna |
| `011001` | 2 Geometría · 3 Pérdida · 6 Identidad | A | ninguna |
| `011101` | 2 Geometría · 3 Pérdida · 4 Modos · 6 Identidad | A | ninguna |
| `100001` | 1 Capacidad · 6 Identidad | — | firme: tang2017simhash; con «?»: 2 papers |
| `100101` | 1 Capacidad · 4 Modos · 6 Identidad | — | con «?»: 1 papers |
| `101001` | 1 Capacidad · 3 Pérdida · 6 Identidad | — | con «?»: 1 papers |
| `101101` | 1 Capacidad · 3 Pérdida · 4 Modos · 6 Identidad | — | con «?»: 1 papers |
| `110001` | 1 Capacidad · 2 Geometría · 6 Identidad | A | con «?»: 1 papers |
| `110101` | 1 Capacidad · 2 Geometría · 4 Modos · 6 Identidad | A | con «?»: 1 papers |
| `111001` | 1 Capacidad · 2 Geometría · 3 Pérdida · 6 Identidad | A | con «?»: 1 papers |
| `111101` | 1 Capacidad · 2 Geometría · 3 Pérdida · 4 Modos · 6 Identidad | A | con «?»: 1 papers |

## C. Redondeo sin cuello de botella (redondeo 1, capacidad 0) — 16 vértices

**Por qué parece imposible.** ¿Cómo se redondea a un conjunto finito sin limitar los bits?

**Cómo se construye.** Retícula no acotada o muy fina (redondear a enteros sin acotar con tanh): hay margen, pero no límite de bits. Con la lectura estricta: sigue siendo factible.

| Vértice | Piezas activas | Otras familias | Evidencia en el corpus |
|---|---|---|---|
| `000010` | 5 Redondeo | — | con «?»: 11 papers |
| `000011` | 5 Redondeo · 6 Identidad | — | con «?»: 1 papers |
| `000110` | 4 Modos · 5 Redondeo | — | con «?»: 9 papers |
| `000111` | 4 Modos · 5 Redondeo · 6 Identidad | — | ninguna |
| `001010` | 3 Pérdida · 5 Redondeo | — | con «?»: 7 papers |
| `001011` | 3 Pérdida · 5 Redondeo · 6 Identidad | — | ninguna |
| `001110` | 3 Pérdida · 4 Modos · 5 Redondeo | — | con «?»: 7 papers |
| `001111` | 3 Pérdida · 4 Modos · 5 Redondeo · 6 Identidad | — | ninguna |
| `010010` | 2 Geometría · 5 Redondeo | — | con «?»: 7 papers |
| `010011` | 2 Geometría · 5 Redondeo · 6 Identidad | — | ninguna |
| `010110` | 2 Geometría · 4 Modos · 5 Redondeo | — | con «?»: 4 papers |
| `010111` | 2 Geometría · 4 Modos · 5 Redondeo · 6 Identidad | — | ninguna |
| `011010` | 2 Geometría · 3 Pérdida · 5 Redondeo | — | con «?»: 7 papers |
| `011011` | 2 Geometría · 3 Pérdida · 5 Redondeo · 6 Identidad | — | ninguna |
| `011110` | 2 Geometría · 3 Pérdida · 4 Modos · 5 Redondeo | — | firme: lin2026ifsq; con «?»: 10 papers |
| `011111` | 2 Geometría · 3 Pérdida · 4 Modos · 5 Redondeo · 6 Identidad | — | ninguna |

## Resumen

- Vértices en alguna familia dudosa: **40** de 64 (A ∪ B ∪ C).
- No definidos con la lectura estricta (A ∪ B): **24**.
- De los dudosos, con evidencia firme en el corpus: `011110`, `100001`; solo ambigua: 24; sin evidencia: 14.
- Que un vértice dudoso tenga evidencia firme muestra que la construcción no es solo teórica.
