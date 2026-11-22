# Calibración SV · shin2017dgr (Shin et al., 2017, arXiv 1705.08690, NIPS 2017)

Versión leída: arXiv v3 (12 dic 2017). El PDF **no trae el material suplementario** al que remite el texto (Sec. 4.2 y Sec. 5).
Extracción: `sueno_vigilia/extraccion/shin2017dgr.json` (10 filas CMO; solo la Tabla 1 tiene cifras, el resto es `solo figura`).

## Contraste con las codificaciones preliminares

Fila de la rúbrica: «Replay generativo profundo | replay_generado | generativo anterior | clasificador y generativo nuevos | condicionado o libre | recordar; generar | maestro | no | un_paso».

- **Confirmo:** nivel `replay_generado` (Sec. 3, Fig. 1); generador = G_{i-1} (GAN, WGAN-GP, Sec. 4); aprendices = solver S_i y generador G_i (Sec. 3.1, Fig. 1b-c); D2 = recordar + generar (el generador nuevo se entrena con mezcla de entradas reales actuales y replay, Sec. 3.1, Fig. 1b); D3 = maestro (y' = S(x'; θ_{i-1}), Eq. 1); D4 = no; D5 = un_paso.
- **Corrijo/precizo D1:** `libre`, no «condicionado o libre». El generador produce solo x' (no pares) y la etiqueta la pone el solver anterior (Sec. 1, Sec. 3.1). Fig. 7 muestra clases balanceadas, pero el texto no dice que el GAN se condicione a la clase. Queda anotado en `dudas`.
- **D6 no recuperable:** Eq. 1 y Sec. 3.1 definen la razón r de datos reales («depende de la importancia deseada de la tarea nueva»), pero el texto principal no da su valor. Los solvers 2-5 de la Tabla 1 (Sec. 3.2) se entrenan «from previous scholar networks», es decir sin datos reales (r no explicitada).
- **Controles:** ER (replay exacto de datos reales con etiqueta del maestro) → D0 = no por la rúbrica (Sec. 0), D3 = maestro. Noise (ruido gaussiano + respuestas del solver anterior) → D0 = `?`. None → D0 = no.
- Tarea A: un solo locus (muestra generada, `00??00`) y ninguna comparación entre vértices: sin filas en `comparaciones`.

## Problemas de la rúbrica

1. **ER no encaja (D0/D1/D3).** ER es el control central del paper (Sec. 4: cota superior con generador perfecto) y difiere de GR solo en el origen de la entrada replay (generador vs. dato real guardado). La rúbrica lo excluye de sueño (Sec. 0, rehearsal real), así que `GR vs ER` queda como `D0: sí → no`, lo cual oculta que lo que cambia es la calidad del generador. Además D1 no tiene valor para «real guardado». Opciones: (a) D0 = no (elegida, rúbrica manda); (b) añadir un valor `real_guardado` a D1 y tratar ER como dimensión. Pido decisión; no la tomé en el código.
2. **D3 maestro aparece fuera del sueño.** ER y LwF (Sec. 4.2) etiquetan con el solver anterior pero sobre datos reales, con D0 = no. D3 se definió por sueño, así que en estos controles D3 = maestro y D0 = no conviven sin regla. Elegí codificar D3 = maestro y anotarlo en `dudas`; falta decir si D3 es `na` cuando D0 = no.
3. **Ruido gaussiano (D0).** El control Noise (Sec. 4.1, Fig. 2; Sec. 4.3, Fig. 6) usa entradas de ruido con etiquetas del maestro. No sale de un modelo aprendido de los datos ni es un aumento fijo. Opciones: D0 = no, D0 = sí con D1 = libre, o `?`. Elegí `?`: la definición de sueño («datos generados por el propio modelo», Sec. 0) no lo decide. Cualquier contraste con Noise es así `dudoso` por la regla B5.4.
4. **D6 sin cifra.** La rúbrica pide copiar la dosis tal cual, pero aquí solo existe un símbolo (r) sin valor y el suplemento falta. Opciones: `?`, o texto con la fórmula (elegí el texto con la fórmula y «valor no reportado»). Falta una convención para «dosis definida pero sin valor» y para el caso límite r = 0 (solvers 2-5 de la Tabla 1, solo sueño).
5. **Confusores no reportados vs. certeza.** El paper no dice si None y GR igualan iteraciones o lote (soñar suma actualizaciones, B4). Como la rúbrica da `establecido` solo si no hay confusores relevantes y no dice qué hacer con confusores *desconocidos*, clasifiqué todo como `ablacion_multiple`/`sugerido`. Con esa regla casi ninguna fila de un paper sin apéndice podría ser `establecido`. Propongo una etiqueta explícita `confusores: no_reportados`.
6. **Locus y bits de un generador GAN.** Los 6 bits están pensados para latentes discretos/continuos de un world model. Para un GAN (WGAN-GP) sobre píxeles, bit 3 (la pérdida de generador es adversaria, la del solver `L` genérica, Eq. 1) y bit 4 (muestreo de un generativo implícito) no tienen regla. Codifiqué `00??00` con `?` en 3 y 4. Falta decidir si el locus en replay generativo es la muestra, la etiqueta del maestro o el par.
7. **Dos aprendices con el mismo sueño y mezcla en lote.** Solver y generador comparten la mezcla real/replay (Sec. 3.1). La rúbrica lo cubre con D2 doble y D6, pero no hay forma de decir que la dosis puede diferir por aprendiz. Menor.
8. **Contrastes de «calidad del sueño».** GR vs Noise y GR vs ER cambian la fidelidad de la distribución de entrada (Sec. 4.3), no una dimensión D0-D6. Quedan expresados como D0/D1 por obligación. Falta una dimensión (o campo `calidad`) para la fidelidad del generador, que es la variable central de este paper.

## Contrastes del paper útiles para la Tarea B

| id CMO | Dimensión | Tipo |
|---|---|---|
| shin2017dgr_m2 (GR vs None, Fig. 2) | D0 no→sí | ablacion_multiple |
| shin2017dgr_m5, m6 (Fig. 3a/b) | D0 no→sí | ablacion_multiple |
| shin2017dgr_m7 (LwF-GR vs LwF, Fig. 5) | D0 no→sí | ablacion_multiple |
| shin2017dgr_m8 (GR vs None, Fig. 6) | D0 no→sí | ablacion_multiple |
| shin2017dgr_m3, m9 (Noise, Fig. 2b y 6) | D0/D1, calidad del sueño | ablacion_multiple |
| shin2017dgr_m4, m10 (ER, Fig. 2b y 6) | D0 (origen de la entrada replay) | entre_sistemas |
| shin2017dgr_m1 (Tabla 1) | D0/D6 (cadena sin datos reales) | ablacion_multiple, única con cifras |

## Log

| 2026-11-22 | SV-0 | arxiv.org/pdf/1705.08690 (curl a papers/shin2017dgr.pdf) | PDF descargado (v3); sin suplemento | sí |
| 2026-11-22 | SV-0 | papers/shin2017dgr.txt (pdftotext -layout) | texto completo extraído; Sec. 3-5, Fig. 1-7, Tabla 1 | sí |
| 2026-11-22 | SV-0 | grep ablat/ratio/iteration/supplement en el texto | sin apéndice; r sin valor; hiperparámetros remitidos al suplemento | no |
