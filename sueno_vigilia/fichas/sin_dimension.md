# Cambios del sueño sin dimensión · candidatos (conjetura)

290 filas de 64 papers cambian algo del sueño que no cabe en D0–D8. Se agrupan por palabras clave (heurística del script, no una codificación): un grupo que aparece en varios papers es **candidato** a dimensión nueva. Es una **conjetura** hasta recodificar.

| Grupo | Filas | Papers |
|---|---|---|
| Otros | 150 | 49 |
| Arquitectura o tipo del generador | 45 | 13 |
| Qué se elige soñar (priorización, selección) | 19 | 8 |
| Tipo de etiqueta (dura, blanda, destilación) | 9 | 6 |
| Espacio o dirección del replay (oculto, hacia atrás) | 19 | 6 |
| Estimador u objetivo del valor | 9 | 5 |
| Regla sináptica o local (downscaling, decaimiento) | 21 | 5 |
| Corrección o penalización de lo soñado | 18 | 5 |

## Arquitectura o tipo del generador

- abbas2020selective (m7): senal de la ponderacion (D7 sigue en filtro): varianza del ensamble (5 redes, MSE) → varianza aprendida → b mejor que a (Figure 8; texto Sec. 5.1.2)
- behrouz2026llmsleep (m5): D8 (serie): nº de niveles de memoria / etapas de consolidación; también arquitectura → b mejor que a (Tabla 3 (Sec. 4.1, «Knowledge Incorpora…)
- cohen2025simulus (m1): recompensa intrinseca (desacuerdo de un ensamble de 4 cabezas, JSD) sumada a la recompensa del modelo durante la imaginacion; apagarla no es una dimension D0-D8 → a mejor que b (Figura 6 (panel Atari 100K), Sec. 3.3)
- hafner2021dreamerv2 (m1): forma del latente que despliega el sueño (categórico → gaussiano), cambia generador y rollouts a la vez; fidelidad no medida → a mejor que b (Tabla 2 (columna Clipped Record Mean), …)
- kaiser2020simple (m1): generador determinista → estocástico con latente discreto (misma arquitectura sin la red de inferencia; ninguna D0-D8 cambia) → b mejor que a (Table 1 (Apéndice A))
- kurutach2018metrpo (m4): número K de modelos del ensamble (1 → 5); cambia a la vez el muestreo de rollouts y la validación → b mejor que a (Figura 4; texto en Sección 6.3)
- li2026dreamersac (m6): forma del latente del generador, categórico 32x32 → gaussiano continuo (bits 2-5 de la Tarea A) → a mejor que b (Tabla 2 (A3 vs A8) y nota; Sección 4.4 …)
- lu2023synther (m19): rasgos latentes generados (actor y crítico específicos → solo actor para ambos) → a mejor que b (Tabla 13, App. F.1)
- meo2025gitstorm (m1): representación latente del generador (Categorical-VAE one-hot → VQ-VAE), que cambia la calidad de lo soñado → a mejor que b (Tabla 7, Apéndice E.3)
- wong2026probdream (m1): K partículas con remuestreo (creencia empírica multimodal) en lugar de una sola muestra gaussiana por paso → a mejor que b (Tabla 1, Sec. 3.1 (texto Sec. 3.1: mejo…)
- ye2021efficientzero (m1): el valor objetivo pasa de la raíz de MCTS con horizonte dinámico l (corrección off-policy basada en modelo) a retorno de k pasos guardado más valor predicho; n… → a mejor que b (Tabla 3 (Sección 5.3); detalle en Tabla…)
- yu2020mopo (m5): tipo de penalización de recompensa (varianza aprendida → desacuerdo del ensamble) → a mejor que b (Tabla 3 (Apéndice D))
- zheng2023ensemble (m1): calidad/diversidad de las transiciones generadas (modelo único determinista → ensamble probabilístico de 7); no cabe en D0–D8; es mediador de fidelidad → b mejor que a (Figura 1a; Sec. 3.1 (texto: 'the agent …)

## Qué se elige soñar (priorización, selección)

- behrouz2026llmsleep (m2): se retira el criterio de selección Top-k por gradiente (D7 sigue en filtro) → mixto (Tabla 3 (Sec. 4.1, «Knowledge Incorpora…)
- ellis2023codeit (m1): muestreo del replay priorizado (prioridad = % de demostraciones resueltas) → uniforme → a ≈ b (Tabla 2 (p. 7), texto de la Sec. 3.3 (p…)
- ha2018worldmodels (m1): temperatura τ del muestreo del generador M (0.10 → 1.15); dificultad/diversidad del sueño y su fidelidad al entorno real (mediador fidelidad) → b mejor que a (Tabla 2 (Sec. 4.5) y Apéndice A.5)
- kurutach2018metrpo (m7): regla de muestreo del siguiente estado en el sueño (modelo al azar por paso → normal ajustada a las predicciones) → mixto (Figura 6; texto en Apéndice D.1)
- lai2020bmpo (m5): distribución de estados de partida (sesgo por valor β = 0.01 → muestreo uniforme β = 0) → a mejor que b (Figura 5(c); texto Sec. 6.3.3)
- liu2024teach (m7): replay uniforme frente a replay priorizado en lo practicado; D8.dosis es serie, no arista → b mejor que a (Results, Alternative model results; Fig…)
- lu2026memdream (m2): se retira el diagnóstico del Analyst; el Consolidator extrae de forma uniforme sobre nodos largos (cambian la selección de objetivos y de operación) → a mejor que b (Tabla 6, fila «w/o Analyst», columna Av…)
- pan2019hillclimb (m2): criterio de selección de estados de búsqueda-control (ascenso sobre V̂ frente a estados del ER con acción on-policy) → a mejor que b (Figura 4, Sec. 6.1 (Discrete Action))

## Tipo de etiqueta (dura, blanda, destilación)

- capone2022dream (m3): imaginación en línea durante la vigilia (entrena la política con pasos simulados, n_fut = 1, sin fase offline) → a mejor que b (Figura 3C, Sec. 3.3)
- jayasinghe2026robots (m13): excitabilidad local solo durante el sueño (tasa ηe_sleep) → a mejor que b (Tabla III (Sección IV, 'Meta-World MT5 …)
- pan2020m2ac (m10): modo de rollout tras la máscara, non-stop → hard-stop (qué estados siguen el rollout) → a mejor que b (Figura 5 abajo; Sec. 5.4)
- singh2022cls (m2): regla de aprendizaje durante el sueño (CHL con contraste plus/minus → hebbiana simple) → a mejor que b (SI Apéndice, Fig. S1 (citada en Sec. 'S…)
- trappe2026phasor (m7): guardas de estabilidad durante el sueño (retroalimentación de κ, patadas de fase, jitter) → b mejor que a (§5.3.4 (s3-03); Figura 10B y texto)
- vandeven2020bir (m11): etiquetas blandas (destilación) → etiquetas duras → a mejor que b (Fig. 8c (barra «−dis»))

## Espacio o dirección del replay (oculto, hacia atrás)

- daniels2022wakesleep (m16): espacio donde se genera y se reproduce el replay (rasgos del extractor frente a observaciones crudas) y acoplamiento entre generador y política (Fig. 1) → a mejor que b (Tabla 4 (Minigrid, 36 lifetimes), A.14,…)
- hasselt2019parametric (m4): sentido del paso imaginado (sucesor imaginado de un estado real → predecesor imaginado de un estado real) → a mejor que b (Figura 2 (centro-derecha), Sección 3, t…)
- jafferjee2020hallucinating (m1): dirección del modelo (sucesor → predecesor); cambia también qué estados reciben la actualización y si el objetivo de bootstrap es un estado real → a mejor que b (Figura 4 y Sec. 5.1, p. 457-458)
- lai2020bmpo (m1): dirección del despliegue (bidireccional → solo hacia adelante) → a mejor que b (Figura 5(b); texto Sec. 6.3.2)
- seslr2025 (m7): además cambia el formato del buffer (rasgos binarios) y se congela un extractor preentrenado → b mejor que a (Tabla I (Comparison with state-of-the-a…)
- vandeven2020bir (m8): replay a nivel oculto → replay a nivel de píxel → a mejor que b (Fig. 8c (barra «−int»))

## Estimador u objetivo del valor

- feinberg2018mve (m5): el crítico se entrena también sobre los estados imaginados (distribución ν, truco TD-k) frente a solo sobre estados reales de β con el mismo objetivo MVE → a mejor que b (Figura 3 (a)-(c); Sec. 3.1 final y Sec.…)
- jafferjee2020hallucinating (m2): longitud del objetivo TD (1 paso → multi-paso con retorno creciente); cambia también si el bootstrap es un estado real → a mejor que b (Figura 4 y Sec. 5.1, p. 457-458)
- li2026dreamersac (m5): objetivo de arranque sobre transiciones imaginadas, TD 1-step → n-step (Ec. 19-20) → b mejor que a (Tabla 2 (A7 vs A3), Sección 4.4 «Effect…)
- nijjer2026dreamrehearsal (m1): canal de aprendizaje del actor (clonación supervisada de trayectorias calificadas frente a gradiente de política con retorno bootstrapped) → a mejor que b (§5 (viñetas de los dos profesores), Fig…)
- weber2017i2a (m9): resumen aprendido por codificador de rollouts (LSTM) con ruta libre de modelo y cabeza de política general → resumen fijo (retorno Monte-Carlo con V al final) … → a mejor que b (Figura 5 derecha; texto Sec. 4.2, p. 6)

## Regla sináptica o local (downscaling, decaimiento)

- gonzalez2020sleep (m6): balance LTP/LTD de la STDP durante el sueño (balanceado frente a A+/A- = 0.0019/0.002) → a ≈ b (Figura 7 suplemento 2A; texto del apart…)
- jayasinghe2026robots (m9): excitabilidad local (ganancia homeostática por neurona), apagada en vigilia y sueño → a mejor que b (Tabla III (Sección IV, 'Meta-World MT5 …)
- lu2026memdream (m4): poda reversible (decay γ=0.2, el nodo sigue accesible y puede restaurarse) → borrado duro (γ=0) → a mejor que b (Tabla 6, fila «w/o Decay», columna Aver…)
- robinson2022sleep (m3): nivel de downscaling sináptico p (fracción de los pesos más pequeños de cada capa puesta a cero antes de entrenar cada tarea): 0 → 0.75 → b mejor que a (Figura 5; texto Sec. III («for later ta…)
- sleephomeo2026 (m1): decaimiento de pesos power-law hacia w_tgt (Ec. 4) y renormalización, encendido junto con el sueño; no se separa de la actividad espontánea con STDP → b mejor que a (Sección 2.3.3, 1er párrafo; Figura 4b (…)

## Corrección o penalización de lo soñado

- jayasinghe2026robots (m7): ancla proximal del sueño al checkpoint consolidado previo (regularización en parámetros) → a mejor que b (Tabla III (Sección IV, 'Meta-World MT5 …)
- pan2020m2ac (m8): penalización α·u de la recompensa imaginada, α = 0.001 → 0 → a mejor que b (Figura 5 abajo; Sec. 5.4)
- robine2023twm (m6): regularizador de entropía del aprendiz (umbralizado Γ=0.1 frente a usual Γ=1.0) → a mejor que b (Figura 15, Apéndice A.1 (Thresholded En…)
- yu2020mopo (m1): penalización de recompensa por incertidumbre del modelo (aplicada / no aplicada) sobre la recompensa del sueño → a mejor que b (Tabla 3 (Apéndice D))
- zheng2023ensemble (m14): regularización robusta (perturbación adversaria FGSM) del valor → b mejor que a (Figura 4 (primera); Sec. 5.2 ('robust r…)
