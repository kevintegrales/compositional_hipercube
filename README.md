# El hipercubo del paquete: ¿ayuda realmente discretizar?

Este repositorio contiene los datos, el código y la trazabilidad del informe final del IPre
**«¿Ayuda realmente discretizar?»** (Kevin Cardemil y Mircea Petrache, Pontificia Universidad Católica de Chile,
diciembre de 2026). El texto del informe (LaTeX, PDF y Word) está en el otro repositorio del proyecto,
[Compositional-Learning-and-Wake-Sleep-Training-of-Neural-Networks](https://github.com/kevintegrales/Compositional-Learning-and-Wake-Sleep-Training-of-Neural-Networks),
carpeta `Informe Final/`.

**Tesis del informe.** Discretizar una representación latente no es una sola intervención. Es un paquete de seis
cambios simultáneos, y la literatura casi nunca aísla cuál de ellos produce la mejora. Cada configuración del
paquete es un vértice de `{0,1}^6`. Cada comparación publicada es un par de vértices. Una ablación limpia cambia
una sola pieza y nada más, así que ocupa una arista. Contar las aristas con ablación limpia mide cuánto del paquete
se ha aislado.

## Guía para quien revisa (persona o IA)

1. Lee esta página completa. La sección [«Cifras del informe y de dónde salen»](#cifras-del-informe-y-de-dónde-salen)
   indica, para cada número del informe, el archivo y el script que lo producen.
2. Las definiciones operativas de los seis bits están en [`rubrica/rubrica.md`](rubrica/rubrica.md). Mandan sobre
   cualquier intuición.
3. Los datos primarios son un JSON por artículo en [`extraccion/`](extraccion/) (corpus general) y
   [`sueno_vigilia/extraccion/`](sueno_vigilia/extraccion/) (extensión). Cada condición trae sus bits, sus dudas, la
   métrica, los valores copiados tal cual y la ubicación exacta en el artículo (tabla, figura o sección).
4. Todo lo demás (CSV, grafos, figuras, fichas) lo generan scripts deterministas, sin modelos de lenguaje. Se puede
   regenerar con los comandos de [«Cómo reproducir»](#cómo-reproducir).
5. [`CLAUDE.md`](CLAUDE.md) tiene las reglas con que trabajaron los agentes: no inventar cifras ni referencias, toda
   cifra con ubicación, y las etiquetas de certeza **establecido / sugerido / conjetura**.

### Los seis bits (orden fijo)

| Bit | Pieza | `1` significa |
|---|---|---|
| 1 | Capacidad | La información del código está acotada (cuello de botella, ruido, esparsidad, diccionario finito). |
| 2 | Geometría | El código entra a la red siguiente como *one-hot* y no como vector. |
| 3 | Pérdida | Se entrena con entropía cruzada sobre clases y no con regresión. |
| 4 | Modos | El modelo puede elegir entre varios futuros o resultados posibles. |
| 5 | Redondeo | El estado se proyecta a un conjunto finito de valores. |
| 6 | Identidad exacta | Dos estados se pueden comparar por igualdad exacta (contar, deduplicar, buscar en una tabla). |

Un `?` significa que el artículo no permite decidir ese bit. La razón queda en el campo `dudas` de la extracción.

### Unidades de análisis

- **Condición:** una variante experimental de un artículo. Es un vértice, o varios candidatos si tiene `?`.
- **Contraste:** la comparación entre dos condiciones de un mismo artículo, con su métrica, valores y resultado.
- **Contraste directo:** los dos extremos están a distancia de Hamming exactamente 1, sin `?` que la cambien.
- **Ablación limpia:** contraste directo con certeza **establecido** y sin confusores relevantes (tamaño,
  estimador del gradiente, hiperparámetros, arquitectura).
- **Arista limpia:** arista del hipercubo con al menos una ablación limpia.
- **Evidencia firme de un vértice:** al menos una condición sin `?` en ese vértice.

## Cifras del informe y de dónde salen

Todas las cifras se reproducen desde los archivos del repositorio. «Directo» significa
`dist_exacta = sí` y `dist_max = 1` en `contrastes.csv`.

### Corpus general (79 artículos)

| Cifra del informe | Archivo | Cómo se obtiene |
|---|---|---|
| Primera ronda: 106 artículos revisados y 59 incluidos; la segunda agregó 20, para un total de 79 | [`corpus/corpus.csv`](corpus/corpus.csv), [`logs/busquedas.md`](logs/busquedas.md) | La segunda ronda (22-11-2026) está en `logs/parcial/ampliacion20_*.md`. |
| 79 artículos, 340 condiciones (101 con «?»), 513 comparaciones | [`hipercubo/resumen_consola.txt`](hipercubo/resumen_consola.txt) | Salida de `python hipercubo/construir.py`. |
| 14 vértices firmes, 36 solo con «?», 14 sin evidencia | [`hipercubo/vertices_cobertura.csv`](hipercubo/vertices_cobertura.csv) | Columna `evidencia`. |
| 7 aristas con contraste directo, 5 con ablación limpia, 56 ablaciones limpias, 46 de ellas en `000000`–`001000` | [`hipercubo/contrastes.csv`](hipercubo/contrastes.csv) | Columnas `dist_exacta`, `dist_max`, `limpia` y `arista`. |
| 62 comparaciones a distancia 0 (solo confusores) | [`hipercubo/contrastes.csv`](hipercubo/contrastes.csv) | Columna `solo_confusores`. |
| Tabla 1 (contrastes directos por pieza: aristas, contrastes, mejor/peor/empate) | [`hipercubo/contrastes.csv`](hipercubo/contrastes.csv) | Contrastes directos agrupados por `bits_cambian`. «Mejor» = gana el extremo con la pieza en `1`. |
| Figura 1 (cobertura) y Figura 2 (dirección por arista) | `Informe Final/codigo/figura_hipercubo.py` (otro repositorio) | `python codigo/figura_hipercubo.py RUTA_A_ESTE_REPO`. Lee `hipercubo/condiciones.csv`, `hipercubo/contrastes.csv` y `rubrica/vertices.csv`. |
| 40 vértices improbables (familias A, B y C) y Tabla 2 | [`rubrica/combinaciones_dudosas.md`](rubrica/combinaciones_dudosas.md) | Salida de `python hipercubo/listas.py`. |
| Los 14 vértices sin evidencia tienen la forma `0????1` | [`hipercubo/vertices_cobertura.csv`](hipercubo/vertices_cobertura.csv) | Filtrar `evidencia = ninguna`. |
| 8 aristas entre vértices firmes sin contraste directo (sección 3.5) | [`hipercubo/vertices_cobertura.csv`](hipercubo/vertices_cobertura.csv), [`hipercubo/contrastes.csv`](hipercubo/contrastes.csv) | Pares de vértices firmes a distancia 1 sin contraste directo (todas tienen algún contraste candidato con «?»; por ejemplo, `wang2024comparativestudyspeech_c1`, `1?0011` frente a `1?0010`, es candidato para `110010-110011`): `001000-101000`, `100000-100001`, `100000-100100`, `100000-101000`, `100010-110010`, `110010-110011`, `110010-111010`, `111010-111110`. |
| 191 comparaciones verificadas contra los textos (190 correctas, 1 ubicación corregida) | [`verificacion/verificacion.csv`](verificacion/verificacion.csv) | Es la ronda que reporta el informe, sobre los primeros 59 artículos. El archivo tiene 198 filas: una revisión posterior agregó 7, todas correctas. |

### Extensión a sueño-vigilia (Tarea A)

| Cifra del informe | Archivo | Cómo se obtiene |
|---|---|---|
| 168 candidatos, 100 incluidos | [`sueno_vigilia/corpus/corpus_sv.csv`](sueno_vigilia/corpus/corpus_sv.csv) | Columna `incluido`. |
| 93 artículos de sueño-vigilia que no estaban en el corpus general, con 191 condiciones (83 con «?») | [`sueno_vigilia/fichas/tarea_a.md`](sueno_vigilia/fichas/tarea_a.md) | Generado por `sueno_vigilia/fichas/generar_fichas.py`. Hay 101 extracciones: los 100 incluidos más `bornschein2015rws`, extraído en la calibración de la rúbrica. Las 8 restantes ya estaban en el corpus general (DreamerV2, DreamerV3 y otras) y se cuentan allí. |
| 39 comparaciones de esos 93 artículos se codifican con los seis bits, ninguna limpia, y solo una es directa: DIAMOND, 1 frente a 3 pasos de muestreo (`000000`–`000100`) | [`sueno_vigilia/cruce/hipercubo_union/contrastes.csv`](sueno_vigilia/cruce/hipercubo_union/contrastes.csv) | Filas cuyo `paper_id` no está en `hipercubo/condiciones.csv`. La directa es `alonso2024diamond_c1`. |
| Unión: 172 artículos, vértices firmes de 14 a 17 (`000011`, `001111`, `011100`), aristas limpias siguen en 5 | [`sueno_vigilia/cruce/hipercubo_union/`](sueno_vigilia/cruce/hipercubo_union/) | `python hipercubo/construir.py --entradas extraccion sueno_vigilia/extraccion --salida sueno_vigilia/cruce/hipercubo_union`. |
| Sueño-vigilia memorizado frente a reponderado (`?01110`→`?01111`), 0,363 → 0,311 bits/píxel en Omniglot con K=3 | [`sueno_vigilia/extraccion/hewitt2020mws.json`](sueno_vigilia/extraccion/hewitt2020mws.json) | Comparaciones `hewitt2020mws_c1`–`c4`, Tabla 1 del artículo; certeza **sugerido**. |

Aclaraciones de redacción. La identidad exacta no tiene ningún contraste **directo**: hay 2 contrastes candidatos con «?» que cambian el bit 6 (`resumen_consola.txt`, «posibles con «?»»). Además, el informe dice que «solo 39 cambian alguna de las seis piezas». Más exacto es que
39 comparaciones se pudieron codificar con los seis bits. De ellas, 26 son del eje «piezas» y 13 comparan
otra cosa (sobre todo el estimador del gradiente). La conclusión no cambia: ninguna es una ablación limpia.

## Extensión a sueño-vigilia

La extensión tuvo dos tareas. Su plan está en [`sueno_vigilia/plan.md`](sueno_vigilia/plan.md) y su estado en
[`sueno_vigilia/ESTADO.md`](sueno_vigilia/ESTADO.md).

- **Tarea A · ¿se aplica el paquete de seis piezas al sueño-vigilia?** Está terminada y es la sección 3.3 del
  informe: se codificaron los artículos de sueño-vigilia con la misma rúbrica y se unieron al hipercubo.
- **Tarea B · ¿cuándo conviene soñar?** Queda como **propuesta de experimento**: no forma parte de los resultados
  del informe. La metodología (roles fijos, dimensiones D0–D8 y configuraciones contexto–mecanismo–resultado) está
  diseñada y se probó en un piloto con el mismo corpus. Sus cifras son preliminares: el criterio solo se verificó en
  las filas «establecido» y no hubo síntesis final. La propuesta, lo que dejó el piloto y los experimentos que
  sugiere están en [`sueno_vigilia/PROPUESTA_TAREA_B.md`](sueno_vigilia/PROPUESTA_TAREA_B.md).

## Explorar los grafos

Descarga o clona el repositorio y abre el HTML en un navegador.

| Grafo | Qué representa |
|---|---|
| [Hipercubo de discretización](hipercubo/grafo.html) | Los 64 vértices y 192 aristas. Un filtro permite ver el corpus general o la unión con sueño-vigilia. |
| [Grafo de sueño-vigilia, piloto de la Tarea B](sueno_vigilia/cruce/grafo.html) | Cada arista compara dos valores de una dimensión del sueño (D0–D8). Es material de la propuesta, no del informe. |

**Cómo leer una arista.** El grafo marca una arista como **revisada** cuando al menos un contraste aísla la pieza con
certeza establecida, y como **dudosa** cuando solo hay contrastes candidatos o evidencia sugerida. Un contraste
con `?` puede caer en varias aristas candidatas: por ejemplo, `?01111` frente a `?01110` cambia con certeza el
bit 6, pero si el bit 1 difiere entre los extremos la distancia es 2. **Un artículo aporta un solo contraste**,
aunque el visor lo muestre en varias aristas candidatas. Aun con todos los bits determinados puede haber
**confusores**: si una variante redondea y además entrena el doble de pasos, la arista está bien ubicada, pero
la mejora podría venir de cualquiera de los dos cambios.

**Conjeturas.** La casilla «Resaltar conjeturas en rojo» marca los 40 vértices que conjeturamos improbables (familias
A, B y C del informe). Un anillo rojo marca cada vértice. Entre sus aristas, el borde café indica que algún
artículo aporta un contraste con los filtros actuales y el rojo que ninguno lo hace.

## Estructura del repositorio

| Ruta | Contenido |
|---|---|
| `docs/` | Encargo (`tarea1_hipercubo.pdf`) y capítulo de referencia (`main.pdf`). |
| `rubrica/` | Rúbrica de los seis bits, los 64 vértices (`vertices.csv`) y los vértices improbables. |
| `corpus/corpus.csv` | Artículos revisados, con enlace, dominio, motivo de inclusión y tablas de origen. |
| `extraccion/` | Un JSON por artículo del corpus general (condiciones, bits, dudas, comparaciones, ubicaciones). |
| `hipercubo/` | `construir.py` (cruce determinista), `listas.py`, CSV de condiciones, contrastes y cobertura, `cobertura.png` y el visor `grafo.html`. |
| `fichas/` | Una ficha por vértice con la evidencia que lo alcanza. |
| `verificacion/` | Verificación independiente de cifras del corpus general. |
| `logs/` | Registro de cada búsqueda (`busquedas.md`) y bitácoras de cada ronda (`parcial/`). |
| `informe.md`, `resumen.md` | Informe de trabajo del hipercubo general, previo al informe final, con las cifras actualizadas a 79 artículos. |
| `sueno_vigilia/` | Extensión: rúbrica, corpus, extracciones, cruce (`cruce/`), verificación, fichas y la propuesta de la Tarea B. |
| `papers/` | Textos descargados de los artículos (no van en git; se bajan con `sueno_vigilia/bajar_textos.py`). |

## Cómo reproducir

Requiere Python 3 y `matplotlib`. Todo es determinista y no usa modelos de lenguaje.

```bash
python hipercubo/construir.py            # corpus general: CSV, cobertura.png y resumen en consola
python hipercubo/listas.py               # combinaciones por artículo y vértices improbables
python hipercubo/construir.py --entradas extraccion sueno_vigilia/extraccion \
       --salida sueno_vigilia/cruce/hipercubo_union          # unión con sueño-vigilia
python hipercubo/grafo_web.py --entradas extraccion sueno_vigilia/extraccion \
       --hipercubo sueno_vigilia/cruce/hipercubo_union --sv-csv sueno_vigilia/corpus/corpus_sv.csv
python sueno_vigilia/cruce/construir_b.py   # piloto de la Tarea B
python sueno_vigilia/fichas/generar_fichas.py
```

En Windows conviene fijar `PYTHONIOENCODING=utf-8` para que la consola muestre bien los acentos.

## Cómo se construyó y sus límites

1. **Corpus.** Partimos de los artículos citados en un capítulo de revisión propio sobre discretización
   (`docs/main.pdf`) y ampliamos por citas y por búsquedas de ablaciones. Cada búsqueda quedó registrada. Entraba
   un artículo si reportaba al menos una comparación numérica entre condiciones que difieren en alguna pieza.
2. **Extracción.** Agentes de Claude Code (Anthropic) aplicaron la rúbrica a cada artículo: Claude Opus para el
   corpus general y Claude Sonnet para la extensión. La regla central fue no inventar: «no encontrado» es una
   respuesta válida y una afirmación sin ubicación no entra.
3. **Cruce.** Los scripts de `hipercubo/` calculan distancias, aristas candidatas y cobertura sin modelos de
   lenguaje.
4. **Verificación.** Lectores independientes cotejaron las cifras de 191 comparaciones del corpus general (más 7 en una revisión posterior). En la
   extensión, un script verificó las cifras contra los textos y se revisó el criterio de las filas «establecido».

**Límites.** Modelos de lenguaje asignaron los bits siguiendo la rúbrica, y esa asignación no tuvo una revisión
humana sistemática; solo las cifras se verificaron de forma independiente. Las 191 comparaciones verificadas son
de los primeros 59 artículos. 101 de las 513 comparaciones están solo en figuras. Varios artículos son de 2026,
sin otras fuentes con que contrastarlos. Estos límites tienden a reducir el número de aristas limpias, no a
aumentarlo.
