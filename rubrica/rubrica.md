# Rúbrica: definición operativa de los seis bits

Objetivo: que dos codificadores distintos asignen el mismo vector de 6 bits a la misma condición.
Fuente: `docs/main.pdf`, caps. I.2, III, IV, V y VI. Todas las codificaciones de ejemplo de este
documento son **preliminares**: salen del texto del capítulo, no de los papers, y se confirman o
corrigen en la Fase 2.

Notación: un vértice es un string `b1 b2 b3 b4 b5 b6` en el orden
**1 Capacidad · 2 Geometría · 3 Pérdida · 4 Modos · 5 Redondeo · 6 Identidad**. Ejemplo: `101110`.

---

## Regla 0 · ¿Qué se codifica? (el *locus*)

Un modelo puede discretizar cosas distintas: el estado latente, el resultado del azar, la acción
latente, el objetivo de la pérdida, tokens de entrada (cap. III.2, Figura 7). Los seis bits se
codifican **respecto de un objeto concreto, el *locus***: la representación que la comparación del
paper manipula. Cada condición registra su locus (`estado`, `azar`, `accion`, `objetivo`,
`tokens_entrada`, `tokens_imagen`, `programa`, …).

- Las piezas se miden sobre el locus **y su predictor/consumidor**: quién lo produce, cómo se entrena
  su predicción (bit 3), qué entrega el predictor (bit 4), cómo lo recibe la red siguiente (bit 2).
- Si en una condición el locus no existe (p. ej., MuZero no tiene variable de azar), se codifica como
  la versión trivial de ese locus en ese modelo: predicción puntual determinista → `000000` en ese
  locus, salvo que haya algo que lo contradiga. Se anota en `dudas`.
- **Si una pieza no aplica** (p. ej., el locus nunca se predice, así que bits 3 y 4 no tienen sentido),
  se codifica `0` y se anota `"na"` en `dudas` para ese bit. El script de la Fase 3 trata los `na`
  como 0, pero los reporta.
- Dos condiciones solo forman un contraste si comparten el locus.

## Regla 0b · Qué no es un bit

Varias comparaciones del capítulo no cambian ninguna pieza del modelo, sino otra cosa. Se registran
igual, como contrastes, pero con un campo `eje` distinto de `piezas`:

- `entorno`: el mismo modelo en entorno con y sin azar (Stochastic MuZero en Go frente a 2048).
  Es la *firma* de la pieza 4 (Tabla 2), no un cambio de vértice: distancia de Hamming 0.
- `horizonte`: error a 1 paso frente a 30 pasos (firma de la pieza 5).
- `estimador`: cambia solo cómo pasa el gradiente (rotation trick). Distancia 0.
- `tamaño`: cambia el tamaño del modelo o la anchura de una capa, no la representación del locus.

Una comparación con `eje = piezas` y distancia 0 indica que todo lo que cambió son confusores.

---

## Bit 1 · Capacidad

**Bit = 1.** El locus tiene un límite de información **explícito y deliberado**, de pocos bits por
unidad. Cuenta cualquiera de estas vías:
- código discreto de K valores por unidad con **log₂ K ≤ 16** (unidad = cada variable/token/símbolo
  que recibe la red siguiente; p. ej., cada una de las 32 categóricas de DreamerV2 lleva 5 bits);
- latente continuo con **ruido calibrado** o con un objetivo de tasa (bits/nats) que el paper usa
  como control de capacidad;
- latente continuo con **esparsidad impuesta** (k activas, activación FTA).

**Bit = 0.** No hay cuello de botella explícito: vector continuo común; retícula muy fina
(> 16 bits por unidad) o no acotada; VAE gaussiano con KL estándar que el paper no presenta como
control de capacidad.

**Ejemplos del capítulo.**
- 1: las 32×32 categóricas de DreamerV2 (cap. IV.1); FSQ de DCWM con 5×3 = 15 códigos por símbolo
  (IV.3); acciones latentes continuas con ruido o esparsidad de Garrido et al. (IV.6); autoencoder
  esparso FTA de Meyer et al. (IV.2).
- 0: autoencoder denso de Meyer et al.; la z gaussiana de la ablación de DreamerV2; el tokenizador
  continuo (KL) de MAR (IV.6).

**Casos dudosos y decisión.**
- *Esparsidad (FTA).* El brief la pone en la pieza 1; la Tabla 3 del capítulo la lista bajo la pieza 2
  («Esparsidad 2»). **Decisión:** esparsidad impuesta → bit 1 = 1, y bit 2 se decide aparte (FTA
  entrega un vector con métrica → bit 2 = 0). Así el contraste denso→FTA de Meyer queda como arista
  de la pieza 1. Es una discrepancia con el capítulo que se reportará en la Fase 3.
- *Predictor angosto de I-JEPA* (1024 → 384 canales; Figura 20 lo marca como aislando la pieza 1).
  **Decisión:** la anchura del predictor es tamaño del modelo, no capacidad del locus: los 384
  canales siguen siendo floats. Se codifica como contraste con `eje = tamaño`, no como arista del
  bit 1. Otra discrepancia con la Figura 20 que se reportará.
- *KL gaussiano (PlaNet/RSSM, VAE).* Limita información en la práctica, pero no se presenta como
  presupuesto. **Decisión:** 0, salvo que el paper ajuste β o una tasa objetivo explícitamente como
  control de capacidad. Si el paper no deja claro, `?`.
- *Bins del objetivo (HL-Gauss, two-hot, C51 reducido a su esperanza).* Los bins son un soporte de la
  pérdida, no un código que se entrega: lo que sale del predictor y se usa es la esperanza, un número
  continuo. **Decisión (Fase 2):** bit 1 = 0. Solo vale 1 si lo que se entrega aguas abajo es el bin
  elegido (o muestreado) y su número es pequeño. Así, el valor por clasificación queda en `001000`.
- *SimNorm y softmax por grupos sin redondeo.* Con la lectura amplia, el vector de probabilidades
  entregado es geometría de símplex (bit 2 = 1, bit 5 = 0). El bit 1 queda en 0 salvo que se imponga
  un límite de información explícito (temperatura fija con ruido, esparsidad dura).
- *Umbral de 16 bits.* Es convencional. Cubre VQGAN con 16 384 = 2¹⁴ códigos (bit 1 = 1) y deja
  fuera la cuantización a precisión numérica (float16, int32).

## Bit 2 · Geometría

**Bit = 1.** La red siguiente recibe el locus en la **base de indicadores** de los K códigos: los K
estados son equidistantes y ortogonales, sin parecido impuesto. Cuenta:
- one-hot o multi-one-hot;
- un índice entero que entra a una **tabla de embeddings propia** (equivale a one-hot × matriz
  aprendida libre: la red puede asignar a cada código un vector independiente);
- un vector de probabilidades sobre los K indicadores (one-hot «blando», Gumbel-softmax sin endurecer).

**Bit = 0.** La red siguiente recibe un vector con **métrica impuesta**: el vector del diccionario
compartido con el codificador (VQ «cuantizado»), los niveles de FSQ, una etiqueta entera usada como
número, o un vector continuo.

**Ejemplos del capítulo.**
- 1: Meyer et al., códigos del VQ-VAE entregados como multi-one-hot (IV.2, Figura 11); DreamerV2
  (vector binario de 1024 con 32 unos, III.1); variante one-hot de DCWM (IV.3).
- 0: Meyer et al., el mismo código entregado como vector del diccionario; DCWM principal (vectores
  FSQ); variante de etiqueta entera de DCWM; todo latente continuo.

**Casos dudosos y decisión.**
- *Índice + embedding aprendido* (tokens de transformers, Mao et al., MAR con VQ). **Decisión:** 1,
  porque el embedding de cada código es libre (no comparte métrica con el codificador). Si el paper
  inicializa o congela el embedding con el diccionario del VQ, entonces 0.
- *El locus no se entrega a ninguna red* (es la salida final, p. ej. un valor). **Decisión:** 0 con `na`.
- *K = 2 por unidad.* Dos puntos siempre son equidistantes, así que one-hot y vector no se distinguen
  en geometría. Se codifica según la forma de entrega, pero se anota en `dudas`.

## Bit 3 · Pérdida

**Bit = 1.** La predicción del locus se entrena con **entropía cruzada sobre un conjunto finito de
clases o bins**. Incluye: CE sobre códigos; two-hot; HL-Gauss; **KL entre distribuciones categóricas**
(es CE menos una entropía que no depende del predictor; p. ej., prior categórica de DreamerV2).

**Bit = 0.** Regresión: MSE, L1, Huber, coseno; KL entre gaussianas; pérdida de difusión (es MSE
sobre el ruido); pérdidas contrastivas (InfoNCE: sus «clases» son ejemplos del lote, no un conjunto
fijo de códigos o bins).

**Ejemplos del capítulo.**
- 1: transición de DCWM que clasifica el código siguiente (IV.3); recompensas y valores two-hot de
  DreamerV3 (IV.1); valor por clasificación HL-Gauss (Farebrother et al., III.2, VI.1); MAR con VQ
  y entropía cruzada (IV.6).
- 0: TD-MPC2 (MSE sobre el latente siguiente, IV.3); DCWM determinista con MSE; MAR con pérdida de
  difusión; I-JEPA.

**Casos dudosos y decisión.**
- *Meyer et al.:* el modelo sobre vectores usa MSE y el one-hot usa CE (IV.2). Se codifican tal cual;
  la nota «entrenar con MSE hizo poca diferencia» se registra como comparación aparte si tiene cifra
  y ubicación; si no, va a `dudas`.
- *Pérdida mixta* (CE en un locus y MSE en otro). Solo cuenta la del locus.

## Bit 4 · Elegir entre modos

**Bit = 1.** El predictor del locus entrega una **distribución categórica o una mezcla sobre
alternativas, y el sistema conserva más de una alternativa** aguas abajo: muestrea, ramifica sobre
ellas (árbol), o entrega la distribución completa a la red siguiente. Incluye: muestrear un código
categórico; mezcla de gaussianas muestreada; K cabezas con asignación dura (MoP-JEPA); pérdida de
difusión (muestrea una distribución multimodal).

**Bit = 0.** El predictor entrega un punto o una distribución unimodal (gaussiana), **o** entrega
una categórica pero el sistema la reduce a un solo valor antes de usarla: su esperanza (valor por
HL-Gauss) o su moda (argmax).

**Ejemplos del capítulo.**
- 1: DCWM estocástico (muestrea el código siguiente, IV.3); Stochastic MuZero (ramifica sobre
  códigos de azar, IV.4); MoP-JEPA (IV.4); MAR con difusión y MAR con CE muestreada (IV.6); prior
  categórica de DreamerV2 en imaginación (IV.1).
- 0: TD-MPC2; DCWM determinista (con MSE o con CE); RSSM gaussiano; valor HL-Gauss (se usa la esperanza).

**Casos dudosos y decisión.**
- *Argmax.* Elige un modo y por eso no promedia; pero no reparte probabilidad entre futuros. El
  capítulo lee DCWM determinista-con-CE como «clasificación sin estocasticidad», separado de la pieza 4.
  **Decisión:** argmax → 0, y se anota `"reduccion": "argmax"` en `dudas`, porque es un caso
  intermedio que podría mover resultados.
- *Gaussiana muestreada.* Es estocástica pero unimodal → 0 (el brief lo dice explícitamente).

## Bit 5 · Redondeo

**Bit = 1.** Durante el rollout o la inferencia, el valor del locus se **reemplaza** por un elemento
de un conjunto finito o reticular de estados válidos, y **es ese valor el que se propaga**. Vías:
vecino más cercano (VQ), redondeo por coordenada (FSQ, LFQ), argmax, **muestrear un código**
(DreamerV2), convergencia a un atractor (proyección a «estados preferidos», V.3). También cuenta
cuando el locus es discreto por construcción (búsqueda simbólica sobre una gramática).

**Bit = 0.** No hay proyección del valor que se propaga. En particular:
- se discretiza solo durante el entrenamiento y se infiere en continuo;
- se discretiza solo **una copia** auxiliar (una clave para comparar), mientras el estado propagado
  sigue continuo — esto puede dar bit 6 = 1 con bit 5 = 0;
- se proyecta a una **variedad continua** (restricciones físicas, norma 1; V.6). Se anota en
  `dudas` como «proyección continua», porque el capítulo la trata como vía alternativa al redondeo.

**Ejemplos del capítulo.**
- 1: VQ-VAE (III.1), FSQ en DCWM, rollouts discretos de la Figura 17 (V.3), muestreo de categóricas
  en DreamerV2; Mao et al. (un parche pasa a un código; el cambio pequeño no lo mueve, IV.5).
- 0: todo latente continuo (TD-MPC2, autoencoder denso y FTA de Meyer, MoP-JEPA, MAR con tokens continuos).

**Casos dudosos y decisión.**
- *Muestreo frente a vecino más cercano.* Muestrear no borra el error «hacia el más cercano», pero
  sí garantiza que el estado propagado sea uno válido. **Decisión:** 1 en ambos casos; se anota el
  mecanismo en la descripción.
- *Retícula no acotada* (redondear a enteros sin `tanh`). Es redondeo con margen pero sin cuello de
  botella: bit 5 = 1, bit 1 = 0. Es justo el vértice que separa la pieza 5 de la 1 (V.2).
- *Meyer et al.* El ejemplo del brief codifica la condición one-hot como `111?00` (bit 5 = 0). Con
  esta rúbrica, si los rollouts de 30 pasos muestrean estados válidos, sería `111?10`. **La rúbrica
  manda**; se verifica en la Fase 2 leyendo cómo se generan los rollouts.

## Bit 6 · Identidad exacta

**Bit = 1.** El **algoritmo** (no el evaluador) contiene una operación cuyo resultado depende de que
dos valores del locus sean exactamente iguales: tablas o cachés indexadas por estado, conteo de
visitas por estado, enumeración del conjunto de códigos (ramificar por cada código), deduplicación,
detección de ciclos, verificación exacta («el programa es correcto o no»), reutilizar una pieza
identificada por su índice como unidad de composición.

**Bit = 0.** No hay comparaciones exactas, o se compara con tolerancia/similitud (distancia,
coseno, kernel).

**Ejemplos del capítulo.**
- 1: Stochastic MuZero (el árbol ramifica por cada código de azar, IV.4); DreamCoder (verifica un
  programa contra los ejemplos de forma exacta, V.4); búsqueda de hipótesis del juego de los números
  (VI.3).
- 0: DreamerV2, DCWM, Meyer et al. (aunque Meyer **mide** con estados contables, eso lo hace el
  evaluador, V.4), MAR, MoP-JEPA.

**Casos dudosos y decisión.**
- *Lookup de embedding.* Toda tabla de embeddings «reutiliza» el vector del código k, pero eso es
  parte de la geometría (bit 2), no una comparación. **Decisión:** no cuenta para el bit 6.
- *Identidad sobre una clave auxiliar* (celdas de Go-Explore, conteo por hash). Hay igualdad exacta
  aunque el estado que se propaga sea continuo → bit 6 = 1, bit 5 = 0. Es una de las «vías
  alternativas» que el proyecto quiere detectar. (Ejemplo ilustrativo, todavía no revisado en el corpus.)
- *NLI.* Hay que ver en la Fase 2 si NLI hace alguna operación por igualdad de tokens o solo los
  embebe. El capítulo (VI.3) conjetura que la identidad es lo que la separa de LPN; eso es una
  conjetura sobre el mecanismo, no una codificación.

---

## Codificaciones preliminares (desde el texto del capítulo)

Sirven para calibrar la rúbrica, no como resultado. Todas se re-codifican leyendo el paper en la Fase 2.

| Condición | Locus | Bits | Nota |
|---|---|---|---|
| DreamerV2, z categórica | estado | `111110` | KL categórico → bit 3 = 1; prior muestreada → bit 4 = 1 |
| DreamerV2, z gaussiana | estado | `000000` | contraste con la anterior: distancia 5 (no separa piezas, como dice IV.1) |
| Meyer, VQ-VAE multi-one-hot | estado | `111??0` | bits 4 y 5 según cómo se generan los rollouts |
| Meyer, mismo código como vector, MSE | estado | `1000?0` | frente al one-hot cambian geometría y pérdida (el matiz de IV.2), y quizá modos |
| Meyer, autoencoder denso | estado | `000000` | |
| Meyer, autoencoder esparso FTA | estado | `100000` | denso→FTA: arista de la pieza 1 (ver decisión de esparsidad) |
| DCWM principal (FSQ, CE, muestreo) | estado | `101110` | |
| DCWM determinista, CE | estado | `101010` | frente a la principal: arista de la pieza 4 |
| DCWM determinista, MSE | estado | `100010` | frente a la anterior: arista de la pieza 3 |
| DCWM con one-hot | estado | `111110` | frente a la principal: arista de la pieza 2 |
| TD-MPC2 | estado | `000000` | |
| Farebrother, valor HL-Gauss | objetivo | `001000` | frente a MSE `000000`: arista de la pieza 3 |
| MoP-JEPA, K cabezas | estado | `000100` | frente a una cabeza `000000`: arista de la pieza 4 |
| Stochastic MuZero | azar | `111111` | frente a MuZero `000000` en ese locus: distancia 6; la evidencia limpia es el eje `entorno` (Go vs 2048) |
| MAR, VQ + CE | tokens_imagen | `111110` | |
| MAR, VQ + difusión | tokens_imagen | `10?1?0` | depende de cómo se entrega y cuantiza el token generado |
| MAR, tokenizador continuo + difusión | tokens_imagen | `000100` | |
| Garrido, acción continua con ruido/esparsidad | accion | `100000` | |
| Mao et al., tokens VQ de entrada | tokens_entrada | `110010` | locus no predicho: bits 3 y 4 = `na` |
| Rotation trick vs STE | — | igual en ambos | `eje = estimador`, distancia 0 |
| I-JEPA, predictor 1024 vs 384 | — | igual en ambos | `eje = tamaño` |

---

## Reglas del cruce (Fase 3, `hipercubo/construir.py`)

El script no toma decisiones de criterio; aplica estas:

1. **Vértices compatibles.** Una condición con `?` se asigna a todos los vértices que se obtienen
   reemplazando cada `?` por 0 y por 1 (2^k vértices) y se marca `ambigua`. Un vértice tiene
   *evidencia firme* si alguna condición sin `?` cae en él; *evidencia ambigua* si solo lo alcanzan
   condiciones con `?`.
2. **Distancia de un contraste.** Se calcula la distancia mínima y máxima sobre todas las
   combinaciones de valores de los `?` (de forma independiente en `a` y en `b`). La distancia es
   *exacta* si mínima = máxima. Los *bits que cambian* son las posiciones donde ambos lados son
   conocidos y distintos; las posiciones con `?` en algún lado se listan aparte como *inciertas*.
3. **Ablación limpia.** Un contraste es limpio si: `eje = piezas`, distancia exacta 1 y
   `certeza = establecido` (el extractor la asigna solo cuando no hay confusores relevantes;
   la lista `confusores` puede contener detalles menores que no la invalidan). Si la distancia
   mínima es 1 pero no es exacta, el contraste se marca *posible arista* y no cuenta como limpio.
4. **Aristas del hipercubo.** Una ablación limpia se asigna a la arista entre los dos vértices
   (exactos) de `a` y `b`. Una arista tiene evidencia si al menos un contraste limpio cae en ella.
5. **Ejes.** Los contrastes con `eje` distinto de `piezas` (entorno, horizonte, estimador, tamaño)
   se cuentan aparte y no generan aristas.
6. **Contraste con distancia 0 y `eje = piezas`.** Se reporta como «solo confusores».

## Factibilidad de los 64 vértices

Archivo: `rubrica/vertices.csv`, generado por `rubrica/generar_vertices.py` (determinista).

**Criterio.** Un vértice es *factible* si existe al menos una construcción coherente con las
definiciones de arriba; *degenerado* si toda construcción es equivalente a otro vértice;
*no definido* si las definiciones se contradicen.

**Resultado con esta rúbrica: los 64 vértices son factibles.** Las tres combinaciones que a primera
vista parecen incoherentes tienen una construcción, y cada una es justamente una «vía alternativa»
de las que discute el capítulo:

1. **Geometría sin redondeo** (bit 2 = 1, bit 5 = 0; 16 vértices). «¿One-hot sin códigos?»: sí, si se
   entrega el vector de probabilidades sobre los K indicadores sin elegir vértice (one-hot blando,
   Gumbel-softmax a temperatura alta, capa de prototipos con regularizador de nitidez). Conserva la
   baja interferencia entre categorías (III.3) sin proyectar.
2. **Identidad sin redondeo** (bit 6 = 1, bit 5 = 0; 16 vértices). Igualdad exacta sobre una clave
   discreta auxiliar mientras el estado propagado sigue continuo (archivo de celdas, conteo por hash).
3. **Redondeo sin cuello de botella** (bit 5 = 1, bit 1 = 0; 16 vértices). Redondeo a una retícula no
   acotada: margen sin límite de bits. Separa la pieza 5 de la 1, que el capítulo V.2 llama «dos caras
   del mismo diseño».

Estos tres grupos se marcan con `dudoso = sí` en el CSV y con su construcción. Juntos suman
**40 vértices dudosos** (los grupos 1 y 2 comparten 8; el 3 no se solapa con ellos) y **24 sin dudas**.

**Lectura estricta alternativa (para decidir en el punto de control).** Si se exige que la geometría
one-hot y la identidad exacta solo existan con códigos duros que se propagan (bit 2 = 1 ⇒ bit 5 = 1 y
bit 6 = 1 ⇒ bit 5 = 1), los grupos 1 y 2 pasan a *no definido*: 16 + 16 − 8 = **24 vértices no
definidos** y 40 factibles. La rúbrica actual usa la lectura amplia porque el brief pide no descartar
con ligereza las vías alternativas.
