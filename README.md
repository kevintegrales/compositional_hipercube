# Discretización y sueño-vigilia en el aprendizaje composicional

¿Qué parte de discretizar una representación explica una mejora? ¿Cuándo ayuda a un algoritmo entrenar con ejemplos imaginados o recuperados de memoria? Este repositorio reúne comparaciones experimentales publicadas y las organiza en dos grafos. Cada grafo permite identificar qué variantes se han probado, qué resultados se observaron y qué efectos siguen sin aislarse.

## Explorar los grafos

Descarga o clona el repositorio y abre el archivo HTML que te interese en tu navegador.

| Grafo | Qué representa | Dónde empezar |
| --- | --- | --- |
| [Hipercubo de discretización](hipercubo/grafo.html) | Cada vértice combina seis decisiones binarias. Dos vértices son vecinos si difieren en una sola. El visor incluye el corpus general y la extensión de sueño-vigilia. | [Resumen del corpus general](resumen.md) · [Qué añade la extensión](sueno_vigilia/fichas/tarea_a.md) |
| [Grafo de sueño-vigilia (*wake-sleep*)](sueno_vigilia/cruce/grafo.html) | Cada arista compara dos alternativas de una misma dimensión, como generar ejemplos durante el sueño o reproducir datos reales guardados. | [Resultados por dimensión](sueno_vigilia/fichas/) · [Tabla de aristas](sueno_vigilia/cruce/aristas_b.csv) |

## Qué se encontró

**Discretización.** Los seis bits representan, en orden, capacidad, geometría de la representación, función de pérdida, modos o futuros posibles, redondeo e identidad exacta. En el corpus general, 59 artículos aportaron 484 comparaciones. Al incorporar sueño-vigilia, la unión alcanzó 152 artículos y 523 comparaciones. Los vértices con una configuración identificada sin ambigüedad pasaron de **14 a 17 de los 64 posibles**. En ambos corpus, solo **5 de las 192 aristas** cuentan con una comparación limpia. Por ejemplo, MoP-JEPA redujo el *Energy Score* de 2,8426 a 2,0766 al pasar de una a seis cabezas de predicción con igual número de parámetros. Sigue pendiente aislar el efecto de la identidad exacta. [Resultados por pieza](informe.md)

**Sueño-vigilia.** Durante la vigilia, el algoritmo aprende de datos externos. Durante el sueño, entrena algún componente con datos generados internamente o con experiencias guardadas que el estudio usa explícitamente para consolidar. De **78 aristas posibles**, 23 tienen comparaciones y 7 incluyen al menos una ablación limpia. De 341 contrastes entre entrenar con y sin sueño, **272 favorecieron al sueño**, 28 favorecieron a la variante sin sueño y 41 fueron empates o resultados mixtos. Solo 26 aislaron el cambio según la rúbrica. En muchos casos, la variante con sueño también recibió más actualizaciones. Ningún contraste aisló qué ocurre al cambiar la función del aprendiz manteniendo el mismo sueño. [Ficha de presencia del sueño](sueno_vigilia/fichas/D0.md) · [Balance de la extensión](sueno_vigilia/ESTADO.md)

## Cómo interpretar una arista

Para explorar la factibilidad, activa **Resaltar conjeturas en rojo** en el hipercubo. El selector permite ver los 20 vértices considerados excesivamente improbables, los 20 considerados improbables o ambos grupos. Un anillo rojo identifica cada vértice marcado. Entre sus aristas incidentes, el borde café indica que al menos un artículo aporta un contraste con los filtros actuales, incluso si la asignación es dudosa. El borde rojo indica que ningún contraste cumple esos filtros. El trazo central conserva el color de evidencia o de pieza. Al seleccionar un elemento puedes leer la razón de la conjetura. Los niveles proceden de la sección 3 de *El hipercubo del paquete: descripciones, combinaciones imposibles y experimento* y son compatibles con que un artículo haya observado la configuración. En el mapa de sueño-vigilia, **Ver conjeturas en rojo** abre esa vista con el corpus correspondiente. Desactiva la casilla para volver a las dimensiones del sueño con tus filtros.

Una **condición** es una variante experimental de un artículo. Un **contraste** compara dos condiciones. Un artículo puede aportar varios contrastes y distintos artículos pueden estudiar la misma arista. Los recuentos indican cuánta evidencia se reunió y en qué dirección apuntó cada comparación.

En el hipercubo, `0` y `1` indican el valor de cada característica en la representación estudiada. Un `?` indica que la descripción disponible deja ese bit sin determinar. Por ejemplo, el contraste `?01111` frente a `?01110` cambia con certeza el último bit, identidad exacta. Si el primer bit coincide en ambos extremos, el contraste cae en una de dos aristas candidatas. Si también cambia el primero, los extremos difieren en dos bits. **El artículo aporta un solo contraste**, aunque el visor pueda mostrarlo en varias aristas candidatas.

Incluso con todos los bits determinados puede haber **confusores**. Si una variante activa el redondeo y además entrena el doble de pasos, la arista está bien localizada, pero la mejora podría deberse a cualquiera de los dos cambios. El grafo marca una arista como **revisada** cuando al menos un contraste aísla la pieza con evidencia calificada como establecida. Queda **dudosa** cuando solo hay contrastes candidatos o evidencia sugerida. [Rúbrica del hipercubo](rubrica/rubrica.md)

## Metodología y datos

La revisión partió de artículos semilla y amplió la búsqueda mediante citas y ablaciones. Modelos de lenguaje codificaron las condiciones con rúbricas explícitas y registraron la métrica, el resultado y su ubicación en el artículo. Después, scripts deterministas cruzaron esas extracciones para construir los grafos. En el corpus general se cotejaron 191 comparaciones con los textos originales. La asignación de bits no tuvo una revisión independiente sistemática. En la extensión se revisaron por separado las 123 filas de sueño inicialmente calificadas como establecidas y se rebajaron 12. [Registro de verificación general](verificacion/verificacion.csv) · [Verificación de la extensión](sueno_vigilia/puntos_de_control.md)

| Para consultar… | Archivos |
| --- | --- |
| Los artículos incluidos y sus extracciones | [Corpus general](corpus/corpus.csv) · [Extracciones generales](extraccion/) · [Corpus de sueño-vigilia](sueno_vigilia/corpus/corpus_sv.csv) · [Extracciones de sueño-vigilia](sueno_vigilia/extraccion/) |
| La evidencia detrás del hipercubo | [Contrastes del corpus general](hipercubo/contrastes.csv) · [Contrastes de la unión](sueno_vigilia/cruce/hipercubo_union/contrastes.csv) |
| El contexto, el mecanismo y el resultado de cada comparación de sueño-vigilia | [Rúbrica de sueño-vigilia](sueno_vigilia/rubrica_sv.md) · [Registros por comparación](sueno_vigilia/cruce/cmo.csv) |
| Los comandos para reconstruir los grafos desde las extracciones | [Guía de reconstrucción](sueno_vigilia/ESTADO.md) |
