# Puntos de control · Extensión sueño-vigilia

El usuario pidió avanzar sin detenerse («empieza con todo; solo detente cuando se agoten los créditos»).
Por eso los resúmenes de punto de control quedan aquí, en vez de esperar aprobación. Cada uno dice qué se
hizo, qué se decidió y qué conviene revisar.

---

## Fase 0 · Rúbrica (cerrada, aprobada por el usuario)

Rúbrica v2 en `rubrica_sv.md`, calibrada con 6 papers. El resumen está en la conversación y en la tabla
«Cambios frente a la v1». Durante la Fase 2 se agregó la v2.1: D0 por sueño y D2 con ruido.

---

## Fase 1 · Corpus (cerrada el 22-11-2026)

**Qué se hizo.** 8 subagentes Sonnet, uno por grupo de búsqueda, revisaron **180 filas**. Tras unir los
identificadores duplicados (el mismo arXiv con dos nombres; lista `ALIAS` en `corpus/unir.py`) quedaron
**168 candidatos distintos** en `corpus/corpus_sv.csv`.

| Resultado | Papers |
|---|---|
| Entran (`incluido = sí`) | 100 |
| Son SV pero sin comparación (`sin_comparacion`) | 14 |
| No entran | 46 |
| Sin texto accesible | 8 |

**Composición de los 100** (antes de la reevaluación del grupo 4). Por nivel: imaginación 33, frontera 31, replay generado 13, núcleo 12, replay real 8.
Por dominio: RL 47, neuro 12, lenguaje 12, continuo 10, composicional 7, percepción 7, mixto 2.
59 tienen comparaciones del sueño con cifras y 33 solo en figuras. Solo 7 aportan a la Tarea A (6 bits).

**Dimensiones más comparadas** (según el corpus; la Fase 2 lo precisa): D0 (hay sueño) 46, D1 (fuente) 35,
D8 (dosis y frecuencia) 30, D6 (horizonte o cierre) 19, fidelidad 15, D7 (curación) 13, D2 (ancla) 10. Casi
nada para D3 (función del aprendiz), D4 (señal) y D5 (reestructuración).

**Decisiones del orquestador.**
1. **Duplicados.** Diez papers aparecían con dos identificadores. Se unificaron con `ALIAS`, prefiriendo el
   id del corpus general cuando existía (p. ej. `hafner2025dreamerv3`).
2. **Conflictos entre grupos.** Prevalece la fila con más evidencia (`sí` > `sin_comparacion` > resto), como
   en el corpus general.
3. **Replay generativo sin la palabra «sueño».** El grupo 4 había excluido el replay generativo clásico (van
   de Ven 2018 y 2020, Atkinson, Ketz y otros) por no presentarse como sueño. La rúbrica lo incluye: el
   camino (a) de la sección 0 no exige el encuadre. Se le pidió al subagente reevaluarlas: pasan a `sv = sí`, nivel `replay_generado`, y entran cinco
   (atkinson2018pseudo, ketz2019world, vandeven2018rtf, vandeven2020bir, kim2025birstudy); Pomponi 2020 queda
   `sin_comparacion`.
4. **Frontera.** 31 papers son frontera. Sobre todo son LLMs cuyo «sueño» reorganiza memoria o contexto sin
   entrenar pesos (sleep-time compute, MemDream), y planificación con el modelo que entrena la política en
   estados reales (MuZero, EfficientZero, Hamrick et al.). Se conservan, marcados, para no perder diseños; el
   informe los reportará aparte.

**Para revisar.**
- Hay pocos papers composicionales con ablaciones del sueño (DreamCoder, ShapeCoder, PLAD, CodeIt). El
  dominio que más interesa al curso es el más pobre en evidencia.
- Los textos de Dyna (Sutton 1990), Hinton et al. 1995, Dayan et al. 1995, Mattar y Daw 2018 y Hopfield
  1983 no son accesibles desde el entorno.
- `serricchio2024daydream` es frontera porque su «sueño» no es una fase separada.

---

## Notas de la Fase 2 (en curso)

- `ellis2023codeit` (CodeIt, arXiv 2402.04858) tiene como primer autor a **Butt et al.**, no a Ellis. Se conserva
  el id para no romper referencias; el informe lo cita por sus autores reales.
- Casos frontera nuevos: `fachechi2019dream` (el «sueño» es una fórmula analítica sobre la matriz de pesos, sin
  datos soñados) y `guzel2025imagined` (sin vigilia que aprenda). El grafo y el mapa tendrán un filtro por nivel.
- **Armonizar en la Fase 3:** SRC en `bazhenov2026src` quedó como `?00010` y en `kubo2025eqprop` como `?00110`
  (difieren en el bit 4). Las espigas son un umbral determinista sobre entrada de Poisson; según la rúbrica el
  bit 4 debería ser 0 (no se conserva más de una alternativa). Revisar antes del cruce.

---

## Pausa a pedido del usuario (22-11-2026, ~19:40 UTC)

- **Fase 2 (cerrada después):** 86 de 101 papers con extracción validada (`sueno_vigilia/extraccion/`). Los 15 pendientes están
  en `sueno_vigilia/cola_fase2_pendiente.txt`; se lanzan con `sueno_vigilia/instrucciones_fase2.md`, uno por
  subagente Sonnet.
- **Cruce B preliminar** (`python3 sueno_vigilia/cruce/construir_b.py`; **sin verificar**, no citar todavía):
  1047 filas CMO (808 de sueño), 43 aristas observadas, 7 con al menos una ablación «establecida». Los
  `establecido` deben revisarse en la Fase 5: varios son «solo figura», y en `feinberg2018mve` la dirección de
  D0 parece invertida (hay que comprobar la orientación de a/b).
- **Pendiente antes del cruce final:** armonizar el bit 4 de SRC (ver arriba), D3 de dream2learn2026 →
  `anticipar` y D4 de WSCL y SESLR → `etiqueta_real`, decidir si los casos frontera entran al mapa (filtro
  por nivel en el grafo) y revisar las 265 filas `sin_dimension` como candidatas a dimensiones nuevas.

### Cambio de procedimiento (a pedido del usuario)
Los 15 papers restantes de la Fase 2 se extraen con **3 subagentes Sonnet de 5 papers cada uno** (agrupados por
tema) en vez de uno por paper, para no repetir 15 veces la lectura de rúbricas e instrucciones. Se aparta de
la regla «un subagente por unidad» de `CLAUDE.md` por decisión explícita del usuario (costo). Cada subagente
escribe un JSON por paper y no acumula contenido entre papers más allá de lo necesario.

## Fase 2 · Extracción (cerrada)
Los 100 papers incluidos tienen extracción validada (101 JSON: incluye la calibración). Los últimos 15 se
hicieron en 3 lotes de 5. Hallazgos que conviene recordar para la Fase 3:
- Muchos papers de RL offline (MOPO, COMBO, EfficientZero, MOReL) cambian **cómo se corrige o penaliza lo
  soñado**, algo que no cabe en D0–D8: candidato a dimensión nueva.
- `zhang2026dreamprover` tiene bit 6 = 1 (Lean verifica cada prueba de forma exacta), igual que DreamCoder y
  MWS: la identidad exacta aparece en el sueño-vigilia simbólico (H-A1), aunque sin contraste propio.
- `zahn2026dreaming` retracta su propio régimen histórico (Sec. 3.5); solo se registró el régimen emparejado.

---

## Fase 3 · Cruce y grafos (cerrada; pendiente de verificación en la Fase 5)

**Armonización previa.** SRC con bit 4 = 0 en los tres papers; D3 `anticipar` en dream2learn2026; D4
`etiqueta_real` en WSCL y SESLR. Se corrigió el lector de `construir_b.py`, que no reconocía la notación
`D8 (serie): …`. La aparente inversión de D0 en MVE no existía: la etiqueta de la arista va en orden
alfabético, y la orientación se toma de las variantes.

**Tarea B** (`cruce/construir_b.py`, `cruce/grafo.html`):
- 1167 filas CMO de 101 papers: 900 de sueño, 81 de vigilia y 186 entre sistemas.
- 78 arcos posibles: 7 revisados, 16 dudosos y 55 sin comparaciones.
- Arcos revisados, con su conteo a favor de cada valor: D0 no/sí 28:272 (341 comparaciones, 27 limpias);
  D1 generada/real guardada 14:18 (42; 7 limpias); D7 filtro/ninguna 26:3 (33; 2 limpias); y cuatro arcos de
  D2 con 1 a 6 comparaciones.
- **D3 (función del aprendiz) no tiene ninguna comparación**: nadie ha probado el mismo sueño entrenando cosas
  distintas.
- Hay 183 filas de series (horizonte, dosis, frecuencia y fidelidad) y 282 sin dimensión. Los grupos que se
  repiten entre papers son candidatos a dimensiones nuevas (**conjetura**): arquitectura del generador
  (11 papers), qué se elige soñar (8), estimador del valor (7), corrección o penalización de lo soñado (5),
  regla sináptica (4), espacio del replay (5) y tipo de etiqueta (7).

**Tarea A** (`cruce/hipercubo_union/`, `hipercubo/grafo.html` regenerado con el filtro de corpus):
- La unión tiene 152 papers y 523 comparaciones. Los vértices firmes pasan de 14 a 17 y las aristas limpias
  siguen en 5. El corpus SV solo aporta 1 arista revisada y 12 dudosas.
- Los 3 vértices nuevos con evidencia firme vienen del corpus SV: `000011` y `001111` (los dos con
  identidad exacta; evidencia firme de DreamCoder, CodeIt y ShapeCoder; MWS solo vía su «?») y `011100`.
- **Pieza 6:** MWS frente a RWS (`?01111` frente a `?01110`) es la primera comparación que puede caer en una
  arista de identidad exacta. Es dudosa por el `?` del bit 1 y tiene certeza «sugerido». Apoya H-A1 sin
  establecerla.

**Advertencia.** Ninguna cifra de la Fase 3 está verificada todavía. Los «establecidos» incluyen filas de
solo figura (`feinberg2018mve`, `robinson2022sleep`, `fachechi2019dream`) y casos frontera. La Fase 5 debe
revisar primero las 123 filas de sueño marcadas `establecido` en la Tarea B, porque de ellas depende el color verde del grafo.

---

## Fase 5 · Verificación (cerrada)

Hecha con **2 subagentes** (decisión del usuario: menos subagentes) más un script.
1. **Cifras, automática** (`verificacion/verificar_auto.py` → `verificacion/auto.csv`): en 1158 filas CMO, las
   763 con cifras aparecen completas en el texto del paper. 3 filas tienen una suma calculada por el extractor
   (declarada como tal) y 3 citan la «Fig. 4» de liu2024teach, que no está en el texto de Europe PMC (sus
   estadísticos sí aparecen). **Ninguna cifra copiada falta.** 373 filas son «solo figura» y no tienen cifras
   que verificar.
2. **Criterio, por subagentes independientes** (sin ver las extracciones; `verificacion/verificacion_sv.csv`):
   de las 123 filas de sueño marcadas `establecido`, se confirmaron 111, 9 bajaron a `sugerido` (7 por
   cómputo o actualizaciones no igualados y 2 por cambiar más de una dimensión) y 3 tenían una dirección sin
   respaldo, que quedó como `mixto` y `sugerido`. Aplicado con `verificacion/aplicar_criterio.py`.
   El orquestador revisó al azar las confirmaciones de MVE (el paper iguala los pasos de gradiente con DDPG) y
   de Robinson et al. (el replay va en la misma pérdida, con 10 000 iteraciones fijas por tarea): son correctas.
3. **Efecto en el cruce:** siguen 7 arcos revisados; D0 tiene 26 ablaciones limpias (antes 27).

**Límite.** El criterio se revisó solo en las filas `establecido`. Las `sugerido` conservan la lectura del
extractor; para ellas solo se verificaron las cifras.

---

## Fase 4 · Fichas (cerrada)

Generadas **por script** (`fichas/generar_fichas.py`), sin subagentes, desde el cruce verificado: una ficha
por dimensión (D0–D8 y fidelidad), una de contexto, una de cambios sin dimensión (candidatos, **conjetura**) y
una de la Tarea A. Correcciones: el cruce ya no forma un arco cuando el valor no cambia tras normalizar
(«filtro — filtro»), y la ficha A lista solo papers con evidencia firme por vértice.
