# Calibración SV · ellis2021dreamcoder (arXiv 2006.08381)

Versión leída: arXiv v1 (15 jun 2020), solo texto principal. El PDF no trae el suplemento (Figuras S1, S11, S13 y sección S4.6), y su título («Growing generalizable, interpretable knowledge with wake-sleep Bayesian program learning») difiere del de la versión PLDI que citó el encargo. Las ablaciones aparecen en la Figura 6, sin cifras en el texto.

## Contraste con las codificaciones preliminares

Confirmo (cita entre paréntesis, páginas del PDF):
- Nivel `nucleo`; generador = biblioteca como modelo generativo P[ρ|L]; aprendiz del sueño de fantasías = red de reconocimiento Q (Eq. 1, p. 5; sección «Dreaming phase», p. 7).
- D2 = `percibir` (Q aprende a predecir programas dada la tarea) y D5 = `un_paso` (un programa por fantasía, p. 7-8).
- Abstracción: no genera datos, la actualizan programas hallados en vigilia (p. 5, 7), D2 = `generar`, D3 = `sin_etiqueta`, D4 = `sí`.

Corrijo o matizo:
- **D3 de las fantasías no es `causa_conocida`.** El paper dice que no entrena a Q con el programa muestreado: «We instead think of dreaming as creating an endless stream of random problems, which we then solve during sleep ... train the recognition network to predict the solutions discovered» (p. 7). La etiqueta la da una búsqueda con verificador exacto. Se codifica `?`.
- **D1 no es `libre` puro.** Los programas salen del prior, pero «for fantasies mapping inputs to outputs, we sample inputs from the training tasks» (p. 8), y las replays parten de programas de vigilia. Se codifica `mezcla`.
- **D6.** «We train on a 50/50 mix of replays and fantasies» (p. 8). No aparece cuántas fantasías por ciclo en el texto principal.
- **Bits (Tarea A), locus `programa`: `001111`.** Bit 1 = 0 (el prior de longitud de descripción no es un límite de bits por unidad); bit 2 = 0 con `na` (el programa no entra a otra red); bit 3 = 1 (Q maximiza log Q(argmax ρ P[ρ|x,L] | x), p. 7); bit 4 = 1 (beam k = 5 marginalizado, p. 7) pese a que el objetivo de entrenamiento es MAP; bit 5 = 1 (discreto por construcción); bit 6 = 1 (verosimilitud 0 o 1 con ejemplos entrada/salida, p. 5), solo en dominios determinísticos.
- **Ablaciones sin cambio de bits.** `sin_abstraccion` tiene la misma codificación `001111` que el sistema completo (distancia 0, «solo confusores» para la Tarea A); `sin_dreaming` difiere en un bit `?` (bit 3).
- D4 de las fantasías = `no` (decisión provisional) se sostiene, pero la dependencia es fuerte: con biblioteca fija las fantasías cambian de calidad (p. 9-10, Figura 4D-E).

## Problemas de la rúbrica

1. **Bit 6 depende del dominio y no de la condición.** «The likelihood is 0 or 1 when x is specified by inputs/outputs, and when learning a probabilistic program, the likelihood is the probability of the program generating the observed task» (p. 5). Hay dominios con verificación exacta (listas, texto) y otros con verosimilitud continua (regex, regresión simbólica con BIC). Opciones: 1 para todo el algoritmo, `?`, o un bit por dominio. Elegí 1 con duda anotada, porque el algoritmo contiene la verificación; falta una regla para algoritmos con verificador exacto solo en parte de los dominios, y la Figura 6A los agrega en un solo gráfico.
2. **Contradicción interna sobre la abstracción.** La sección 0 dice que no es sueño por sí sola y que se codifica en D4 del ciclo; B1 dice que cada fase de sueño, incluida la de abstracción, es un «sueño» propio con sus dimensiones. Además, por la definición de **Aprendiz** («parámetros actualizados con pérdidas calculadas sobre sueños») la biblioteca no es aprendiz del sueño de abstracción, porque aprende de programas de vigilia. Opciones: D0 = `sí` con dudas, D0 = `na`, o no registrar sueño. Elegí `sí` con D1, D5 y D6 = `na`.
3. **D3 no tiene valor para «etiqueta dada por una búsqueda con verificador».** Ninguno de `causa_conocida`, `critico`, `maestro` o `sin_etiqueta` describe «la solución hallada por búsqueda sobre un problema soñado» (p. 7-8). Elegí `?`. Propongo agregar `busqueda_verificada`.
4. **D0 apagada cambia varias cosas, y la regla «ablación = una dimensión» no la cubre.** Quitar el modelo de reconocimiento apaga fantasías, replays y la guía de la búsqueda en vigilia; las demás dimensiones pasan a `na`. Opciones: `ablacion` (D0 única) o `ablacion_multiple`. Elegí `ablacion_multiple`, con certeza `sugerido`. Hace falta decir si D0 cuenta como una dimensión aunque arrastre un aprendiz y un rol de vigilia.
5. **Las replays no encajan en «sueño» ni en «no es sueño».** Son programas hallados por el propio modelo en tareas reales y guardados («replays ensure that the recognition model ... does not forget», p. 7), mezclados en el mismo lote que las fantasías (p. 8). La sección 0 excluye «repetir datos reales guardados», pero aquí lo guardado es una solución generada por el modelo. Opciones: tratarlas como parte del sueño con D1 = `mezcla`, o fuera. Elegí lo primero; sin ablación fantasía-sin-replay en el texto principal, no se puede separar su efecto.
6. **D4 binaria no distingue mecanismos de reestructuración.** El paper compara refactorización semántica, compresión sintáctica (Exploration-Compression) y memorización de soluciones (baselines Memorize, p. 13). Las tres son `D4 = sí`, así que el contraste que el paper diseña para aislar la compresión («To isolate the role of compression», p. 13) no cambia ninguna dimensión. Propongo subvalores (`refactoriza`, `comprime`, `memoriza`) o una dimensión D4b.
7. **El contexto B3 es por experimento, pero la evidencia viene agregada.** La Figura 6A junta seis dominios con `observacion` simbólica y de imagen y con `estocastico` distinto. Con una fila por figura, esos rasgos quedan en `?`. Opciones: una fila por dominio (imposible sin cifras ni suplemento) o una fila agregada con rasgos `?`. Elegí lo segundo. Hace falta un valor `mixto` o una regla de agregación.
8. **Las ablaciones sin cifras se vuelven filas CMO con `solo_figura`.** Todas las ablaciones (Figura 6A, 6B) carecen de cifras en el texto principal, que es el único material de la v1; no se leyeron valores a ojo. La rúbrica permite `solo figura`, pero no dice si una fila así entra al mapa de brechas. Si el cruce las cuenta por certeza y dirección, estas cinco filas pesarían como las que tienen cifras.

## Contrastes del paper útiles para la Tarea B

| id CMO | dimensión | tipo |
|---|---|---|
| ellis2021dreamcoder_m1 | D0 (fantasías y replays) sí → no | ablacion_multiple |
| ellis2021dreamcoder_m2 | D0 y D4 (abstracción) sí → no | ablacion_multiple |
| ellis2021dreamcoder_m3 | D0 a biblioteca fija (Figura 6B) | ablacion_multiple |
| ellis2021dreamcoder_m4 | D0 (ambas fases) no → sí; con cifras: 3.7% frente a 79.6% (p. 9) | ablacion_multiple |
| ellis2021dreamcoder_m5 | D4 (refactoriza frente a comprime) | entre_sistemas |

Ninguna es `ablacion` limpia; el texto principal no trae la ablación aislada de fantasías ni de replays.

## Log

| 2026-11-22 | SV-0 | https://arxiv.org/pdf/2006.08381 (curl a papers/ellis2021dreamcoder.pdf) | PDF v1 descargado, 4.8 MB; título difiere del del encargo | sí |
| 2026-11-22 | SV-0 | pdftotext -layout papers/ellis2021dreamcoder.pdf | 999 líneas; solo texto principal, sin suplemento S1-S13 | sí |
| 2026-11-22 | SV-0 | grep local (ablat, without, dream, sleep, fantas, replay, Table, Figure, horizon, ratio, mix) | ubicadas Fig. 6A-B, p. 7-8 (dreaming, 50/50), p. 9 (3.7% a 79.6%), p. 13 | sí |
