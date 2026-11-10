# Combinaciones que parecen imposibles de implementar

Generado por `hipercubo/listas.py`. Con la **lectura amplia** de la rúbrica (la aprobada en la Fase 0) ninguna de las 64 combinaciones es imposible: todas tienen al menos una construcción. Pero hay tres familias que a primera vista parecen contradictorias, y con la **lectura estricta** (exigir códigos duros que se propagan para tener geometría one-hot o identidad exacta) las familias A y B pasarían a «no definido».

## A. One-hot sin códigos (geometría 1, redondeo 0) — 16 vértices

**Por qué parece imposible.** ¿Cómo se entrega un one-hot si nunca se elige un código?

**Cómo se construye.** One-hot blando: se entrega el vector de probabilidades sobre K códigos sin elegir vértice (softmax o Gumbel-softmax a temperatura alta, capa de prototipos, SimNorm). Con la lectura estricta: **no definido**.

| Vértice | Piezas activas | Otras familias | Evidencia en el corpus |
|---|---|---|---|
| `010000` | 2 Geometría | — | ambigua: hansen2024tdmpc2, macfarlane2026nli, mao2022, nakhaei2026temporal, oord2017vqvae, wang2026highfreqlatent |
| `010001` | 2 Geometría · 6 Identidad | B | ninguna |
| `010100` | 2 Geometría · 4 Modos | — | ambigua: macfarlane2026nli, nakhaei2026temporal, oord2017vqvae |
| `010101` | 2 Geometría · 4 Modos · 6 Identidad | B | ninguna |
| `011000` | 2 Geometría · 3 Pérdida | — | ambigua: caron2020swav, caron2021dino, macfarlane2026nli, nakhaei2026temporal, oord2017vqvae, wang2026highfreqlatent |
| `011001` | 2 Geometría · 3 Pérdida · 6 Identidad | B | ninguna |
| `011100` | 2 Geometría · 3 Pérdida · 4 Modos | — | ambigua: caron2020swav, caron2021dino, macfarlane2026nli, nakhaei2026temporal, oord2017vqvae, song2025decodingreg |
| `011101` | 2 Geometría · 3 Pérdida · 4 Modos · 6 Identidad | B | ninguna |
| `110000` | 1 Capacidad · 2 Geometría | — | ambigua: hansen2024tdmpc2, macfarlane2026nli, mao2022, meo2025gitstorm, nakhaei2026temporal, oord2017vqvae, scannell2025dcwm, wang2026highfreqlatent |
| `110001` | 1 Capacidad · 2 Geometría · 6 Identidad | B | ambigua: meo2025gitstorm |
| `110100` | 1 Capacidad · 2 Geometría · 4 Modos | — | ambigua: macfarlane2026nli, meo2025gitstorm, nakhaei2026temporal, oord2017vqvae, scannell2025dcwm |
| `110101` | 1 Capacidad · 2 Geometría · 4 Modos · 6 Identidad | B | ambigua: meo2025gitstorm |
| `111000` | 1 Capacidad · 2 Geometría · 3 Pérdida | — | ambigua: caron2020swav, caron2021dino, macfarlane2026nli, meo2025gitstorm, nakhaei2026temporal, oord2017vqvae, scannell2025dcwm, wang2026highfreqlatent |
| `111001` | 1 Capacidad · 2 Geometría · 3 Pérdida · 6 Identidad | B | ambigua: meo2025gitstorm |
| `111100` | 1 Capacidad · 2 Geometría · 3 Pérdida · 4 Modos | — | ambigua: caron2020swav, caron2021dino, macfarlane2026nli, meo2025gitstorm, nakhaei2026temporal, oord2017vqvae, scannell2025dcwm, song2025decodingreg |
| `111101` | 1 Capacidad · 2 Geometría · 3 Pérdida · 4 Modos · 6 Identidad | B | ambigua: meo2025gitstorm |

## B. Identidad exacta sin redondeo (identidad 1, redondeo 0) — 16 vértices

**Por qué parece imposible.** ¿Cómo se compara por igualdad exacta un estado continuo?

**Cómo se construye.** Se compara una clave discreta auxiliar (hash, celda) mientras el estado que se propaga sigue continuo (conteo con SimHash, archivo de celdas de Go-Explore). Con la lectura estricta: **no definido**.

| Vértice | Piezas activas | Otras familias | Evidencia en el corpus |
|---|---|---|---|
| `000001` | 6 Identidad | — | ninguna |
| `000101` | 4 Modos · 6 Identidad | — | ninguna |
| `001001` | 3 Pérdida · 6 Identidad | — | ninguna |
| `001101` | 3 Pérdida · 4 Modos · 6 Identidad | — | ninguna |
| `010001` | 2 Geometría · 6 Identidad | A | ninguna |
| `010101` | 2 Geometría · 4 Modos · 6 Identidad | A | ninguna |
| `011001` | 2 Geometría · 3 Pérdida · 6 Identidad | A | ninguna |
| `011101` | 2 Geometría · 3 Pérdida · 4 Modos · 6 Identidad | A | ninguna |
| `100001` | 1 Capacidad · 6 Identidad | — | firme: meo2025gitstorm, tang2017simhash |
| `100101` | 1 Capacidad · 4 Modos · 6 Identidad | — | ambigua: meo2025gitstorm |
| `101001` | 1 Capacidad · 3 Pérdida · 6 Identidad | — | ambigua: meo2025gitstorm |
| `101101` | 1 Capacidad · 3 Pérdida · 4 Modos · 6 Identidad | — | ambigua: meo2025gitstorm |
| `110001` | 1 Capacidad · 2 Geometría · 6 Identidad | A | ambigua: meo2025gitstorm |
| `110101` | 1 Capacidad · 2 Geometría · 4 Modos · 6 Identidad | A | ambigua: meo2025gitstorm |
| `111001` | 1 Capacidad · 2 Geometría · 3 Pérdida · 6 Identidad | A | ambigua: meo2025gitstorm |
| `111101` | 1 Capacidad · 2 Geometría · 3 Pérdida · 4 Modos · 6 Identidad | A | ambigua: meo2025gitstorm |

## C. Redondeo sin cuello de botella (redondeo 1, capacidad 0) — 16 vértices

**Por qué parece imposible.** ¿Cómo se redondea a un conjunto finito sin limitar los bits?

**Cómo se construye.** Retícula no acotada o muy fina (redondear a enteros sin acotar con tanh): hay margen, pero no límite de bits. Con la lectura estricta: sigue siendo factible.

| Vértice | Piezas activas | Otras familias | Evidencia en el corpus |
|---|---|---|---|
| `000010` | 5 Redondeo | — | ambigua: bu2025laof, liang2025clam, macfarlane2026nli, mao2022, nakhaei2026temporal, oord2017vqvae, smap2026, wang2026highfreqlatent, yu2024magvit2, zhu2025contrec |
| `000011` | 5 Redondeo · 6 Identidad | — | ninguna |
| `000110` | 4 Modos · 5 Redondeo | — | ambigua: chen2025softvq, li2024mar, liang2025clam, lin2026ifsq, macfarlane2026nli, nakhaei2026temporal, oord2017vqvae, smap2026, zhu2025contrec |
| `000111` | 4 Modos · 5 Redondeo · 6 Identidad | — | ninguna |
| `001010` | 3 Pérdida · 5 Redondeo | — | ambigua: liang2025clam, macfarlane2026nli, nakhaei2026temporal, oord2017vqvae, song2025decodingreg, wang2026highfreqlatent, zhu2025contrec |
| `001011` | 3 Pérdida · 5 Redondeo · 6 Identidad | — | ninguna |
| `001110` | 3 Pérdida · 4 Modos · 5 Redondeo | — | ambigua: li2024mar, liang2025clam, macfarlane2026nli, nakhaei2026temporal, oord2017vqvae, song2025decodingreg, zhu2025contrec |
| `001111` | 3 Pérdida · 4 Modos · 5 Redondeo · 6 Identidad | — | ninguna |
| `010010` | 2 Geometría · 5 Redondeo | — | ambigua: liang2025clam, macfarlane2026nli, mao2022, nakhaei2026temporal, oord2017vqvae, wang2026highfreqlatent, zou2026lossless |
| `010011` | 2 Geometría · 5 Redondeo · 6 Identidad | — | ninguna |
| `010110` | 2 Geometría · 4 Modos · 5 Redondeo | — | ambigua: liang2025clam, macfarlane2026nli, nakhaei2026temporal, oord2017vqvae |
| `010111` | 2 Geometría · 4 Modos · 5 Redondeo · 6 Identidad | — | ninguna |
| `011010` | 2 Geometría · 3 Pérdida · 5 Redondeo | — | ambigua: caron2021dino, liang2025clam, macfarlane2026nli, nakhaei2026temporal, oord2017vqvae, song2025decodingreg, wang2026highfreqlatent |
| `011011` | 2 Geometría · 3 Pérdida · 5 Redondeo · 6 Identidad | — | ninguna |
| `011110` | 2 Geometría · 3 Pérdida · 4 Modos · 5 Redondeo | — | firme: caron2021dino, li2024mar, liang2025clam, lin2026ifsq, macfarlane2026nli, nakhaei2026temporal, oord2017vqvae, song2025decodingreg, yu2024magvit2, yu2024multitask |
| `011111` | 2 Geometría · 3 Pérdida · 4 Modos · 5 Redondeo · 6 Identidad | — | ninguna |

## Resumen

- Vértices en alguna familia dudosa: **40** de 64 (A ∪ B ∪ C).
- No definidos con la lectura estricta (A ∪ B): **24**.
- De los dudosos, con evidencia firme en el corpus: `011110`, `100001`; solo ambigua: 22; sin evidencia: 16.
- Que un vértice dudoso tenga evidencia firme muestra que la construcción no es solo teórica.
