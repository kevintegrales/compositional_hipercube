# Informe · El hipercubo del paquete

Qué combinaciones de las seis piezas de la discretización ha evaluado la literatura, y qué cambió cada una.
Las etiquetas de certeza son las del capítulo: **establecido** (hay un experimento controlado), **sugerido** (evidencia indirecta o con confusores) y **conjetura** (opinión nuestra). Las cifras de papers pasaron por una verificación independiente (190 verificadas, 1 corregida, 0 no encontradas); las del capítulo no, y se avisa cuando una cifra se apoya solo en una figura.

## 1. Cobertura

Revisamos 106 papers; 59 traen comparaciones útiles. De ellos salen 305 condiciones (cada una con su vector de seis bits) y 484 comparaciones.

- **14 de 64 vértices** tienen una condición observada sin dudas. Otros 34 solo los alcanzan condiciones con algún bit en «?», y 16 no tienen nada.
- **5 de 192 aristas** tienen una ablación limpia: distancia de Hamming 1, sin confusores relevantes. Si contamos cualquier contraste directo, aunque tenga confusores, son solo 7 aristas.
- Otras 62 comparaciones cambian algo que no es una pieza (tamaño, estimador, tokenizador) y terminan a distancia 0.

| Pieza | Aristas con contraste directo | Papers | Aristas limpias |
|---|---|---|---|
| 1 Capacidad | 3 | 6 | 1 |
| 2 Geometría | 1 | 1 | 1 |
| 3 Pérdida | 1 | 9 | 1 |
| 4 Modos | 1 | 5 | 1 |
| 5 Redondeo | 1 | 2 | 1 |
| 6 Identidad | 0 | 0 | 0 |

La pérdida parece la pieza mejor cubierta, pero es una sola arista (000000 a 001000) repetida en nueve papers. La identidad exacta no tiene ningún contraste: el único intento, el conteo con SimHash, cambia además la capacidad.

## 2. Qué dicen los contrastes, pieza por pieza

Los conteos de esta sección son de contrastes directos (distancia exacta 1), limpios o no. No son estudios independientes: un paper puede aportar diez.

**Pérdida.** Clasificar gana en 35 de 59 contrastes, pierde en 12 y el resto es mixto o empate. La división es entre entornos. En línea, ayuda: 54,2 frente a 49,6 en TD-MPC2 con 80 tareas (**establecido**; leído del texto de la Figura 9) y 18,74 frente a 15,88 en el crítico de un LLM entrenado con PPO (Start Classifying, Tabla 1a). En offline no es un cambio que se enchufe sin más. Zhang et al. obtienen con IQL 61,6 frente a 74,1 (Tabla 1) y 16,5 frente a 60,8 (Tabla 2) a favor de MSE, mientras que con ReBRAC el resultado va de 80,6 frente a 81,2 (Tabla 1) a 89,4 frente a 76,8 (Tabla 2) a favor de CE (**establecido**). En potenciales interatómicos regresionar parece ganar, pero esa cifra no pasó por la verificación (**sugerido**).

**Modos.** Es la evidencia más pareja: la pieza activa gana en 22 de 30 contrastes, en cinco papers distintos. El mejor aislado es MoP-JEPA, con K=6 cabezas frente a K=1 y parámetros igualados: Energy Score 2,0766 frente a 2,8426 (Tabla 2; **establecido**). Todos los vértices implicados tienen el estado continuo, de modo que elegir entre futuros no exige discretizar. Ojo con la cifra del capítulo (≈0,85 frente a 0,02–0,09), que no aparece en la versión de arXiv que leímos.

**Capacidad.** Limitar la información gana en 15 de 29 contrastes y empata en 8. La esparsidad en Meyer et al. es el caso más claro: 574 ± 57 frente a 382 ± 33 y 1033 ± 130 frente a 866 ± 94 contra un autoencoder denso (Tabla 1; **sugerido**, los intervalos del segundo par casi se tocan). La arista limpia, un VAE con control de tasa, da 32,92 dB frente a 32,61 dB con el mismo rFID (Tabla 16).

**Redondeo.** Aquí la pieza activa casi no gana: 2 de 13 contrastes, con 6 en contra y 4 mixtos. Diez de esos 13 son de un solo paper, Garrido et al. (continuo frente a VQ), y los otros tres de Gaussian-VAE-VQ, que da 32,75 dB (rFID 0,294) frente a 32,47 dB (0,322) a 1,00 bpp, y un resultado mixto a 0,25 bpp (**establecido**, pero pequeño). Ninguno mide el régimen donde el capítulo espera la ventaja: rollouts largos con ruido pequeño frente al margen. El mejor indicio es Discrete-JEPA: pierde a 10 pasos (LPIPS 0,0028 frente a 0,0001 de I-JEPA) y gana a 1000 (0,0242 frente a 0,1554), con la dimensión del token, la pérdida y la tasa de aprendizaje cambiadas a la vez (**sugerido**).

**Geometría.** One-hot frente a vector no tiene un ganador. En DCWM la diferencia solo se ve en una tarea (solo figura). Meyer et al. confirma que su variante one-hot rinde mucho más (674 ± 21 frente a 382 ± 33 en el laberinto con abertura, 1324 ± 64 frente a 866 ± 94 con llave y puerta), pero ahí cambian geometría, pérdida y quizá redondeo (**sugerido**).

**Identidad exacta.** Sin evidencia. NLI, el ejemplo del capítulo, no hace ninguna comparación exacta de tokens según la extracción; la explicación por identidad sigue siendo una **conjetura**.

## 3. Dónde coincidimos con el capítulo y dónde no

Coincide: la Figura 20 dice que la pieza 6 no tiene experimento que la aísle, y la revisión lo confirma. También que la pérdida y los modos tienen contrastes limpios, y que el éxito de DreamerV2 mezcla piezas: sus números (0,25 con latentes discretos, 0,19 sin ellos, 0,16 sin KL balancing; Tabla 2) cambian cinco bits a la vez.

Se matiza:
- **Meyer et al. no aísla la geometría.** Su one-hot frente a vector cambia dos o tres bits. Los rollouts propagan códigos válidos, de modo que el redondeo también vale 1.
- **Garrido et al. aísla más el redondeo que la capacidad.** VQ y continuo con ruido o esparsidad tienen ambos capacidad limitada, y los niveles no están igualados.
- **I-JEPA** estrecha el predictor de 1024 a 384 canales: es tamaño del modelo, no capacidad del latente.
- **MAR no aísla la pérdida.** Con el mismo tokenizador VQ la difusión da FID 7,82 y la entropía cruzada 8,79; pero dejan sin decidir la geometría y el redondeo. El salto a 3,50 viene de cambiar el tokenizador (rFID 1,43 frente a 5,87).
- **«Clasificar siempre ayuda»** no sobrevive al offline ni al caso de química.

## 4. Combinaciones sin evidencia que valdría la pena probar (conjetura)

- **100100**: capacidad más modos, sin redondeo ni geometría one-hot. K cabezas sobre un latente continuo con ruido calibrado. Debería dar la elección entre futuros sin el costo del redondeo.
- **101100**: capacidad, CE y modos sin proyectar. Separaría el redondeo del resto del paquete, que hoy casi siempre viaja junto.
- **100001**: igualdad exacta sobre una clave auxiliar con el estado continuo. Es la única vía que vemos para tocar la pieza 6 sin discretizar.

## 5. Un experimento para el hueco principal

El diseño factorial del capítulo VI.2, con una columna más: representación (continua o discreta) × capacidad (libre o igualada con ruido calibrado) × pérdida (MSE o CE) × entorno (sin azar o con azar) × horizonte (1 o 30 pasos), y la geometría dentro de lo discreto. Para la pieza 6, correrlo sobre NLI frente a LPN con un brazo continuo con ruido calibrado y una clave discreta auxiliar para comparar por igualdad. Si ese brazo recupera la ventaja de NLI, la identidad exacta sobra; si no, queda como candidata (**conjetura**). La medida que más falta es el error de rollout a distintos horizontes con el ruido por paso controlado.

## 6. Conclusiones

1. **Casi nadie ha desarmado el paquete.** Cinco aristas limpias de 192. La mayor parte de lo que se cita a favor de discretizar viene de comparaciones que mezclan varias piezas.
2. **La pérdida y los modos son lo que mejor sostiene la evidencia,** y no requieren discretizar el estado. La pérdida depende del entorno (en línea sí, offline no); los modos funcionan sobre todo donde el futuro se bifurca.
3. **Capacidad y redondeo, tal como están medidos, no muestran una ventaja clara de lo discreto.** El redondeo casi no gana, pero casi todo lo medido es reconstrucción o un paso; la hipótesis de los rollouts largos sigue sin una prueba limpia.
4. **La geometría no tiene ganador universal** y solo está medida a medias.
5. **La identidad exacta es hoy una conjetura sin evidencia.** Si el capítulo tiene razón en algo propio de lo discreto, es aquí.
6. **Falta reportar mejor.** En 92 de 305 condiciones no se pudo decidir algún bit: nadie dice cuántos bits lleva el código, cómo entra a la red siguiente o si se muestrea. Con eso en cada ablación, la cobertura limpia sería bastante mayor.

## Límites

La codificación de bits la hicieron modelos de lenguaje siguiendo la rúbrica; solo las cifras pasaron por un verificador independiente, y 101 de 484 comparaciones están en figuras sin cifra. No pudimos leer Stochastic MuZero y varios papers son de 2026, sin otra fuente con la que contrastarlos. Conviene que una persona revise la codificación de los vértices con evidencia firme antes de citar nada fuera de este documento.
