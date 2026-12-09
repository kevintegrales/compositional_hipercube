# Resumen

> Resumen de trabajo previo al informe final del IPre («¿Ayuda realmente discretizar?», diciembre de 2026), con las cifras actualizadas al corpus de 79 papers.

## 1. Resultados

Cuando un paper dice que «discretizar mejoró el resultado», casi nunca sabe cuál de seis cosas fue la responsable: cuánta información cabe en el código, cómo se entrega a la red, con qué pérdida se entrena, si se pueden conservar varios futuros posibles, si se redondea y si se pueden comparar estados por igualdad exacta. Nos preguntamos qué combinaciones de esas seis se han probado y qué cambió en cada una. Hay 64 combinaciones posibles.

**Lo principal es que casi nadie las ha separado.** Leímos 79 papers con comparaciones útiles y solo 14 de las 64 combinaciones tienen algo observado sin dudas. De las 192 comparaciones posibles entre combinaciones vecinas, únicamente cinco están bien aisladas, una por pieza salvo la última, que no tiene ninguna (**establecido**). La mayoría de los resultados que se citan a favor de discretizar sale de comparaciones que cambian varias piezas a la vez; DreamerV2 es el ejemplo: su mejora (0,25 frente a 0,19 sin latentes discretos) mezcla cinco.

**Qué se sostiene mejor.**
- **Elegir entre futuros** ayuda de forma bastante pareja: gana en 25 de 33 contrastes, en siete papers. El mejor aislado, MoP-JEPA, baja el error de 2,8426 a 2,0766 al usar varias cabezas en vez de una. Y no hace falta discretizar el estado para conseguirlo (**establecido**).
- **La pérdida** (clasificar en vez de regresar) depende del contexto. En aprendizaje por refuerzo en línea suele ayudar (54,2 frente a 49,6 en TD-MPC2). Pero en offline no es un cambio gratuito: con IQL, la entropía cruzada rinde 16,5 donde la regresión rinde 60,8 en una de las tablas de Tarasov et al. (**establecido**, con matices).

**Qué no se sostiene tanto.**
- **Redondear y limitar la capacidad**, medidos con lo demás igualado, no muestran una ventaja clara de lo discreto. El mejor caso aislado de redondeo da una diferencia mínima y mixta (32,75 frente a 32,47 dB), pero mide reconstrucción, no predicción a largo plazo, que es donde el capítulo esperaba el beneficio. Discrete-JEPA sugiere ese patrón, pierde a 10 pasos y gana a 1000, con otras cosas cambiadas a la vez (**sugerido**).
- **La geometría** (one-hot frente a vectores) no tiene un ganador universal, y su mejor ejemplo mezcla dos o tres piezas.

**Lo que sigue en blanco.** La identidad exacta no tiene ninguna comparación. Es la pieza que el capítulo considera más propia de lo discreto, y por ahora es una **conjetura** sin evidencia. Los 14 vértices sin ninguna evidencia combinan la identidad exacta con una capacidad no acotada, justo la región de los sistemas de síntesis de programas. Hay 8 aristas cuyos dos extremos ya están implementados pero sin un contraste directo; dos aíslan la identidad: el conteo exacto de SimHash frente a un pseudo-conteo por similitud, y las unidades de habla deduplicadas frente a las mismas unidades sin deduplicar (**conjetura**).

**Frente al capítulo.** Se confirma que la pieza 6 no tiene experimento y que la pérdida y los modos sí. Se matiza que Meyer et al. no aísla la geometría y que Garrido et al. aísla más el redondeo que la capacidad. La cifra de MoP-JEPA que cita el capítulo (0,85 frente a 0,02–0,09) no aparece en el texto que leímos. Y apareció un caso donde clasificar pierde.

## 2. Metodología

**Por qué papers y no combinaciones.** Una combinación sola no tiene «efecto»: el efecto aparece al compararla con otra. Si hubiéramos buscado 64 veces «¿alguien probó esta combinación?», habríamos encontrado los mismos papers una y otra vez, y la tentación de inventar coincidencias. Hicimos lo contrario: leer los papers, anotar de cada comparación qué piezas cambiaban, y dejar que un programa, sin modelos de lenguaje, cruzara todo con el cubo.

**Combinación, contraste y ablación limpia.** Cada condición experimental es un vector de seis ceros y unos, una esquina del cubo. Un contraste es la comparación entre dos condiciones. Es una ablación limpia si cambia exactamente una pieza y no hay otras diferencias importantes, como el tamaño, la arquitectura o los hiperparámetros. Si el paper no permite decidir una pieza, el bit queda en «?» y la comparación no cuenta como limpia, aunque quizás lo sea.

**Qué papers entraron.** Partimos de las referencias del capítulo y ampliamos siguiendo citas y buscando ablaciones. Entra el que reporta al menos una comparación numérica entre dos condiciones que difieren en alguna pieza. En la primera ronda revisamos 106 y quedaron 59; una segunda ronda dirigida a tokenizadores, pérdidas, redondeo e identidad agregó 20, para un total de 79.

**Cómo evitamos inventar citas.** Cada cifra lleva su paper y su tabla. Después otros lectores, que no habían visto nuestras fichas, comprobaron 191 comparaciones contra el texto original: 190 coincidían y en una estaba mal la tabla. Lo que solo aparece en una figura se anotó sin cifra.

**Límites.** Los vectores de bits los decidieron modelos de lenguaje siguiendo una rúbrica; solo las cifras tuvieron verificación independiente, así que conviene que una persona revise las combinaciones con evidencia firme. Hay 101 condiciones (de 340) con algún bit sin decidir. Las 191 comparaciones verificadas son de los primeros 59 papers. Casi todo lo bien aislado es evidencia «sugerida», no «establecida». No se pudo leer Stochastic MuZero y varios papers son de 2026, sin otras fuentes con las que contrastarlos. Las cifras del capítulo no se verificaron.

**Preguntas abiertas**
- ¿Qué pasa con la identidad exacta cuando se separa de las otras cinco piezas?
- ¿La ventaja del redondeo crece con el horizonte en predicciones largas, y no solo en reconstrucción?
- ¿El efecto de la pérdida sigue siendo así fuera del aprendizaje por refuerzo?
- ¿Cuántos de los «?» se resolverían leyendo los apéndices con más cuidado?
