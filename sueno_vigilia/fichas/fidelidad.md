# fidelidad · Fidelidad

_Calidad de lo soñado: generador perfecto o imperfecto, temperatura, ruido (serie)._

Ficha generada por `sueno_vigilia/fichas/generar_fichas.py` a partir del cruce verificado (Fase 5). Las cifras están copiadas de los papers; «solo figura» = la comparación está en una figura sin números.

## Arcos con comparaciones

**Ninguno.** El corpus no contiene ninguna comparación entre dos valores de esta dimensión (brecha).

## Por qué funciona, según los propios papers (un ejemplo por paper)

- **alonso2024diamond** (m1): con un paso, el predictor da la esperanza sobre reconstrucciones posibles, fuera de distribución si la posterior es multimodal; un solver iterativo conduce a un modo (Sec. 5.2)
- **buckman2018steve** (m4): Pie de la Figura 1, p. 2: «MVE diverges due to model errors»
- **capone2022dream** (m4): Tras mejorar, la política accede a estados nuevos que el modelo congelado no predice (p. ej. recompensas positivas); «This is probably due to the fact...» (Sec. 3.2).
- **chen2025dreamgym** (m8): §4.1.1 (p. 5): «Leveraging knowledge this way reduces hallucinations and improves factuality for knowledge-intensive state predictions»
- **ding2026dynaweb** (m6): Sec. 5.4: la mejora «does not arise merely from increased model capacity or prompting, but from grounding policy optimization in a world model explicitly trained to capture web interaction dynamics»
- **franceschelli2024dream** (m4): «dream-like imagination is well-suited to complement the scarce information provided by a sparse environment when a limited amount of real experience is available» (§5.3, p. 9); hipótesis de fondo: Overfitted Brain, los sueños corruptos evitan el sobreajuste …
- **golden2022sleep** (m6): El paper concluye que las propiedades de la entrada que impulsa el disparo durante el sueño no son esenciales: basta actividad aleatoria similar a la de vigilia en H y O (Results, «Sleep can protect synaptic configuration…», último párrafo).
- **ha2018worldmodels** (m1): Sec. 4.5: «By making the temperature τ an adjustable parameter of the M model, we can see the effect of training the C model on hallucinated virtual environments with different levels of uncertainty»; y «controlling the tradeoff between realism and exploitabi…
- **hafner2021dreamerv2** (m1): §3.2, «Categorical latents»: «While we do not know the reason why the categorical variables are beneficial, we state several hypotheses» (p. ej., un prior categórico puede ajustar perfectamente el posterior agregado y predecir cambios multimodales)
- **kaiser2020simple** (m7): Apéndice A «Long model training»: «Our best results were obtained with much 5 times longer training of the world models»
- **kemker2018fearnet** (m3): Sec. 7 (p. 9): la covarianza Σc almacenada es lo que más pesa en el tamaño del modelo; con Σc diagonal «performance degrades, but FearNet still works».
- **lai2020bmpo** (m8): los modelos bidireccionales reducen el error compuesto: el error del modelo se acumula max(k1,k2) pasos en vez de k1+k2 (Sec. 5; Figura 1, pie)
- **lesort2019genmodels** (m10): GAN con replay se beneficia de la calidad y estabilidad de sus muestras (Sección V.A.2)
- **llmdream2026** (m4): Sec. 5: el modelo «stored plausible wrong details as fact» y el agente trata su memoria como hecho al responder.
- **lu2023synther** (m1): Sec. 3.1 (p. 4): «we hypothesize a large part of the failure of prior methods [34, 51] is due to a weaker generative model»

## Series (77 filas; no forman arcos)

| Paper | Fila | Cambio | Métrica | Valor a | Valor b | Resultado | Ubicación |
|---|---|---|---|---|---|---|---|
| alonso2024diamond | m1 | 3 pasos → 1 paso de eliminación de… | Mean HNS | 3.052 | 1.962 | a mejor que b | Tabla 7, Apéndice L |
| alonso2024diamond | m2 | 3 pasos → 1 paso de eliminación de… | retorno | 86.9 | 41.9 | a mejor que b | Tabla 7, Apéndice L; Figura 4, Sec… |
| alonso2024diamond | m3 | 3 pasos → 1 paso de eliminación de… | retorno | 3698.5 | 6687.0 | b mejor que a | Tabla 7, Apéndice L |
| buckman2018steve | m5 | oráculo → ruidoso (10% de transici… | muestras necesarias frente a TD (Figura… | «5× fewer samples than model-… | «2× speedup over TD learning»… | a mejor que b | Pie de la Figura 1, p. 2 |
| ding2026dynaweb | m6 | LLM congelado sin ajuste → WM ajustado con transici… | Success rate (%) | 20.9 | 31.0 | b mejor que a | Figura 4 (valores impresos); Sec. … |
| ding2026dynaweb | m7 | LLM congelado sin ajuste → WM ajustado con transici… | Success rate (%) | 28.6 | 35.4 | b mejor que a | Figura 4 (valores impresos); Sec. … |
| golden2022sleep | m6 | tasa por neurona de H → tasa uniforme (media de … | desempeño en Task 1 (azar = 0.5), media… | 0.70 ± 0.03 | 0.67 ± 0.05 | a ≈ b | S4 Fig, leyenda (E-F); Results, «S… |
| golden2022sleep | m7 | tasa por neurona de H → tasa uniforme (media de … | desempeño en Task 2 (azar = 0.5), media… | 0.68 ± 0.05 | 0.69 ± 0.03 | a ≈ b | S4 Fig, leyenda (E-F); Results, «S… |
| kaiser2020simple | m7 | modelo con entrenamiento… → 5× más largo (sin D) | puntaje medio (desv. est.), 5 corridas | 5.2 (9.7) | 12.8 (17.2) | b mejor que a | Table 2 (Apéndice D); Fig. 8a |
| kaiser2020simple | m8 | modelo con entrenamiento… → 5× más largo (sin D) | puntaje medio (desv. est.), 5 corridas | 762.8 (331.5) | 1480.0 (288.2) | b mejor que a | Table 2 (Apéndice D); Fig. 8a |
| kaiser2020simple | m9 | modelo con entrenamiento… → 5× más largo (sin D) | puntaje medio (desv. est.), 5 corridas | 4539.9 (2470.4) | 2204.8 (776.5) | a mejor que b | Table 2 (Apéndice D); Fig. 8a |
| kemker2018fearnet | m3 | covarianza completa Σc → diagonal Σc (serie) | Ωbase (retención del conocimiento base;… | 0.942 | 0.781 | a mejor que b | Tabla 6, Sec. 7 (p. 9) |
| kemker2018fearnet | m4 | covarianza completa Σc → diagonal Σc (serie) | Ωnew (recuerdo de la clase nueva; mayor… | 0.805 | 0.877 | b mejor que a | Tabla 6, Sec. 7 (p. 9) |
| kemker2018fearnet | m5 | covarianza completa Σc → diagonal Σc (serie) | Ωall (todos los datos vistos; mayor es … | 0.959 | 0.800 | a mejor que b | Tabla 6, Sec. 7 (p. 9) |
| lesort2019genmodels | m10 | GAN (muestras nítidas) → VAE (muestras borrosas) | Fitting Capacity (%), mayor es mejor | 95.81±0.31 (GAN) | 79.38±4.40 (VAE) | a mejor que b | Table I (Fitting Capacity en %, úl… |
| lesort2019genmodels | m11 | GAN (muestras nítidas) → VAE (muestras borrosas) | Fitting Capacity (%), mayor es mejor | 81.52±0.87 (GAN) | 54.49±3.24 (VAE) | a mejor que b | Table I (Fitting Capacity en %, úl… |
| llmdream2026 | m4 | transcripción limpia → detalle en 5% de turnos | recall final, % (media ± DE sobre 3 his… | 76 ± 5 | 76 ± 5 | a ≈ b | Tabla 2, columna Final recall; Sec… |
| llmdream2026 | m5 | transcripción limpia → detalle en 10% de turnos | recall final, % (media ± DE sobre 3 his… | 76 ± 5 | 71 ± 2 | mixto | Tabla 2, columna Final recall; Sec… |
| llmdream2026 | m6 | transcripción limpia → detalle en 20% de turnos | recall final, % (media ± DE sobre 3 his… | 76 ± 5 | 69 ± 2 | a ≈ b | Tabla 2, columna Final recall; Sec… |
| llmdream2026 | m7 | transcripción limpia → detalle en 40% de turnos | recall final, % (media ± DE sobre 3 his… | 76 ± 5 | 60 ± 4 | a mejor que b | Tabla 2, columna Final recall; Sec… |
| llmdream2026 | m8 | transcripción limpia → texto aleatorio en 5% de… | recall final, % (media ± DE sobre 3 his… | 76 ± 5 | 78 ± 4 | a ≈ b | Tabla 2, columna Final recall; Sec… |
| llmdream2026 | m9 | transcripción limpia → texto aleatorio en 10% d… | recall final, % (media ± DE sobre 3 his… | 76 ± 5 | 77 ± 5 | a ≈ b | Tabla 2, columna Final recall; Sec… |
| llmdream2026 | m10 | transcripción limpia → texto aleatorio en 20% d… | recall final, % (media ± DE sobre 3 his… | 76 ± 5 | 70 ± 5 | mixto | Tabla 2, columna Final recall; Sec… |
| llmdream2026 | m11 | transcripción limpia → texto aleatorio en 40% d… | recall final, % (media ± DE sobre 3 his… | 76 ± 5 | 76 ± 3 | a ≈ b | Tabla 2, columna Final recall; Sec… |
| llmdream2026 | m12 | transcripción limpia → detalle en 40% de turnos | recall multisesión, % (media ± DE) | 71 ± 7 | 45 ± 5 | a mejor que b | Tabla 2, columna Multi-session rec… |
| llmdream2026 | m13 | transcripción limpia → texto aleatorio en 40% d… | recall multisesión, % (media ± DE) | 71 ± 7 | 73 ± 12 | a ≈ b | Tabla 2, columna Multi-session rec… |
| llmdream2026 | m16 | transcripción limpia → detalle en 40% de turnos | pérdida nocturna, puntos (exactitud de … | 8 ± 2 | 21 ± 2 | a mejor que b | Tabla 2, columna Overnight loss; S… |
| llmdream2026 | m17 | transcripción limpia → texto aleatorio en 40% d… | pérdida nocturna, puntos (exactitud de … | 8 ± 2 | 14 ± 3 | a mejor que b | Tabla 2, columna Overnight loss; S… |
| llmdream2026 | m18 | transcripción limpia → detalle en 40% de turnos | % de preguntas correctas | 75% (reescritura limpia, mism… | 40% de 67 preguntas | a mejor que b | Sec. 4.2, párrafo «Many answers ap… |
| llmdream2026 | m19 | transcripción limpia → texto aleatorio en 40% d… | % de preguntas correctas | 75% (reescritura limpia, mism… | 79% de 57 preguntas | a ≈ b | Sec. 4.2, párrafo «Many answers ap… |
| lu2023synther | m1 | VAE (Marginal 0.942, Cor… → difusión (Marginal 0.989… | retorno de evaluación final, TD3+BC | 27.1±2.1 | 45.9±0.9 | b mejor que a | Tabla 1, Sec. 3.1 |
| lu2023synther | m2 | VAE (Marginal 0.942, Cor… → difusión (Marginal 0.989… | retorno de evaluación final, IQL | 15.2±2.2 | 46.6±0.2 | b mejor que a | Tabla 1, Sec. 3.1 |
| lu2023synther | m3 | GAN (Marginal 0.959, Cor… → difusión (Marginal 0.989… | retorno de evaluación final, TD3+BC | 24.3±1.9 | 45.9±0.9 | b mejor que a | Tabla 1, Sec. 3.1 |
| lu2023synther | m4 | GAN (Marginal 0.959, Cor… → difusión (Marginal 0.989… | retorno de evaluación final, IQL | 15.9±2.4 | 46.6±0.2 | b mejor que a | Tabla 1, Sec. 3.1 |
| lu2026memdream | m7 | sondas del LLM Dreamer → sondas por reglas (serie) | poder discriminativo (fracción de sueño… | 0.15 (alineación 0.35; cobert… | 0.36 (alineación 0.37; cobert… | b mejor que a | Tabla 10 (Apéndice E.2); Sec. 4.4,… |
| peng2018deepdynaq | m9 | modelo preentrenado → inicialización aleatoria | tasa de éxito en epoch 100 | .6624 | .6132 | a mejor que b | Tabla 1, columna Epoch = 100 |
| peng2018deepdynaq | m10 | modelo preentrenado → inicialización aleatoria | tasa de éxito en epoch 300 | .7840 | .7628 | a mejor que b | Tabla 1, columna Epoch = 300 |
| peng2018deepdynaq | m11 | modelo preentrenado → inicialización aleatoria | tasa de éxito en epoch 100 | 0.6056 | 0.5904 | a mejor que b | Tabla 1, columna Epoch = 100 |
| peng2018deepdynaq | m12 | modelo actualizado con e… → modelo congelado | tasa de éxito en epoch 100 | .6624 | .5884 | a mejor que b | Tabla 1, columna Epoch = 100 |
| peng2018deepdynaq | m13 | modelo actualizado con e… → modelo congelado | tasa de éxito en epoch 300 | .7840 | .6412 | a mejor que b | Tabla 1, columna Epoch = 300 |

_37 filas más en `sueno_vigilia/cruce/series.csv`._
