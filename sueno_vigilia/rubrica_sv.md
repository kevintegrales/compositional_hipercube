# Rúbrica · Sueño-Vigilia (Tarea A + Tarea B)

Estado: **v2 (Fase 0)**, corregida tras calibrar con 6 papers (`sueno_vigilia/calibracion/`). El registro de
cambios frente a la v1 está al final. Plan general en `sueno_vigilia/plan.md`.
Objetivo: que dos codificadores distintos asignen los mismos roles y los mismos valores a la misma condición.

---

## 0 · Qué es un algoritmo sueño-vigilia (SV)

Un algoritmo es **SV** si cumple las dos condiciones:
1. **Vigilia:** una fase que aprende con datos externos (observaciones, tareas, interacción con el entorno).
2. **Sueño:** una fase offline, separada de la vigilia, que entrena al menos un componente con datos que
   **no llegan del exterior en ese momento**. Hay dos caminos:
   - (a) datos **producidos internamente**: muestras del generativo, rollouts imaginados, programas fantaseados,
     actividad que la propia red genera a partir de ruido; o
   - (b) datos **reales guardados** que se repiten, siempre que el paper **presente explícitamente esa fase
     como sueño, consolidación tipo sueño, dreaming o wake-sleep**.

La dimensión D1 (fuente) distingue los dos caminos. El camino (b) sin ese encuadre no entra: el experience
replay de DQN o el rehearsal genérico de aprendizaje continuo solo aparecen como **controles** dentro de un
paper SV (p. ej. el replay exacto frente al generativo en Shin et al. 2017).

**Qué no es sueño, aunque el paper lo use:**
- planificar en el momento de actuar sin entrenar nada con lo imaginado (MPC puro). Si comparte el generador
  con una variante que sí sueña, sirve de control de D0 (ver B4);
- aumentar datos con transformaciones fijas que no salen de un modelo (recortes, ruido sobre la entrada).

**Vigilia frente a sueño, caso a caso.** Una actualización es de **vigilia** si su entrada es un dato externo
presente y lo único interno es una inferencia directa sobre ese dato (un latente muestreado de q(h|x) con x
real: la fase wake de RWS). Es de **sueño** si la entrada del aprendiz contiene al menos un elemento que se
generó o se recuperó de memoria sin que llegara un dato externo nuevo (Dreamer parte de un estado real, pero
despliega estados y recompensas imaginados).

**Niveles** (campo `nivel`; se registra, no se fusiona):
- `nucleo`: el paper lo llama wake-sleep, sueño o fantasía y sueña con datos generados;
- `imaginacion`: entrena política o valor con rollouts imaginados;
- `replay_generado`: aprendizaje continuo con muestras de un generativo;
- `replay_real`: el paper lo llama sueño o consolidación tipo sueño, pero repite datos reales guardados;
- `frontera`: cumple a medias. Ejemplos: el sueño parte solo de ruido (SRC); la búsqueda sobre el modelo
  entrena la política en estados reales (MuZero). Se dice por qué.

---

## Tarea A · Seis bits

Se usa **`rubrica/rubrica.md` sin cambios**: los 6 bits, la Regla 0 del locus, la Regla 0b de los ejes y las
reglas del cruce. Se agregan dos campos por condición:

- `fase`: `vigilia`, `sueño` o `ambas`, según en qué fase se usa el locus codificado. Si el mismo locus es
  continuo en una fase y discreto en la otra (SRC: activaciones continuas en vigilia, espigas binarias en el
  sueño), se registran **dos condiciones**, una por fase, que no forman contraste entre sí.
- `rol_locus` (opcional): `generador`, `sueño` o `aprendiz`, para comparar locus entre papers.

**Aclaraciones para casos que aparecieron en la calibración** (aplican la rúbrica general, no la cambian):
- *Latentes Bernoulli* (máquinas de Helmholtz, SBN): K = 2 por unidad. Bit 2 se codifica según la forma de
  entrega y se anota que con K = 2 no se distingue. Bit 3 = 1 si la predicción del latente se entrena con
  log-verosimilitud Bernoulli (es CE sobre 2 clases). Bit 4 = 1 si se muestrea, aunque sea una sola muestra
  (como DreamerV2). Bit 1 = 1 solo si el paper usa el número de unidades como control de capacidad; si no, `?`.
- *Generativo implícito sobre píxeles* (GAN de replay): locus `tokens_imagen` o `representacion`. Bit 3 = 0
  (la pérdida adversaria no es CE sobre un conjunto finito). Bit 4 = 1 si se muestrea de ruido (distribución
  multimodal, por analogía con la regla de difusión). Se anota la analogía en `dudas`.
- *Bit 6 que depende del dominio* (DreamCoder: verificación exacta en listas y texto, verosimilitud continua
  en otros): si el paper reporta por dominio, una condición por grupo de dominios; si solo reporta el
  agregado, bit 6 = `?` con la explicación.

---

## Tarea B · Roles fijos y dimensiones

### Principio
Se codifica la **función** de cada parte, no el objeto que la implementa. Los roles existen en todo algoritmo
SV por definición, así que nadie tiene que elegir qué mirar: solo identificar quién cumple cada rol.

### B1 · Roles

| Rol | Definición operativa |
|---|---|
| **Fuente** | De dónde salen los datos del sueño: un generador aprendido, una memoria de datos reales, o ambos. |
| **Sueño** | El dato que consume el aprendiz en la fase de sueño: una muestra, una trayectoria, un programa con su salida, un ejemplo repetido. |
| **Aprendiz** | Cada componente cuyos parámetros cambian con el sueño (por gradiente o por una regla local). Si hay varios, se listan todos. |
| **Vigilia** | Lo que se actualiza con datos externos. |
| **Ciclo** | Cómo se alternan vigilia y sueño: orden, frecuencia y fases offline que no son sueño (p. ej. la abstracción de DreamCoder). |

Reglas:
- **Varios sueños.** Si hay más de una fase de sueño con aprendices distintos, cada una es un **sueño** propio
  (`sueños: [...]`) con sus dimensiones. Una fase offline que **no entrena ningún aprendiz con datos** (la
  abstracción de DreamCoder reescribe la biblioteca a partir de los programas de la vigilia) **no es un
  sueño**: va en el ciclo y en D5.
- **Rol vacío:** `?` con la razón en `dudas`. Si la condición no tiene sueño (control de D0), los roles del
  sueño son `na`.
- Un componente puede tener dos roles (el generador también es aprendiz en el replay generativo); se anota.

### B2 · Dimensiones

Valores permitidos: los listados, `?` (el paper no permite decidir; la duda va en `dudas`) o `na` (no aplica).
D0 y D5 son **del sistema**; D1–D4, D6 y D7 son **de cada sueño**; D8 se registra como serie.

**D0 · Hay sueño** (sistema). `no` / `sí`.

**D1 · Fuente del sueño.** De dónde sale lo que se sueña.
- `generada`: muestras de un modelo aprendido (generativo, modelo del mundo, biblioteca de programas).
- `real_guardada`: datos reales almacenados que se repiten.
- `ruido`: actividad que parte de ruido no aprendido, a lo sumo calibrado con estadísticas agregadas de los
  datos (SRC: trenes de Poisson con los promedios de píxeles; el control «Noise» de Shin et al.).
- `mezcla`: más de una de las anteriores en el mismo sueño. Se dice cuáles y en qué proporción (D8). Ejemplo:
  DreamCoder mezcla fantasías (generadas) con replays de programas hallados en la vigilia (sus soluciones se
  guardan junto con la tarea real, así que cuentan como `real_guardada`).

**D2 · Ancla.** Desde dónde parte cada sueño generado. Es `na` si D1 = `real_guardada`.
- `libre`: del prior, sin partir de ningún dato real (Helmholtz, fantasías de DreamCoder).
- `condicionado`: de una etiqueta, tarea o clase, sin un ejemplo real concreto.
- `anclado_real`: de un estado, ejemplo o documento real concreto (Dreamer, MBPO; Dreaming de Behrouz et al.
  parte de un documento C).
- `estadistico`: de una estadística agregada de los datos reales, sin ejemplos (SRC).
- `mezcla`: se dice cuáles.

**D3 · Función del aprendiz.** Para qué se entrena con el sueño. Un valor por aprendiz.
- `percibir`: inferencia o reconocimiento amortizado (de datos a causas).
- `actuar`: política, valor o modelo de recompensa usados para decidir.
- `recordar`: el sueño sustituye o refuerza datos antiguos para evitar el olvido.
- `incorporar`: el sueño sirve para fijar conocimiento **nuevo** de la vigilia reciente en memoria de largo plazo.
- `generar`: el generador se entrena con sus propios sueños (autodestilación).
- `anticipar`: el sueño prepara para tareas futuras aún no vistas (v2.1).

**D4 · Señal del sueño.** Contra qué se compara lo que el aprendiz produce sobre el sueño.
- `causa_conocida`: el sueño trae su respuesta exacta porque se conoce lo que lo generó (Helmholtz: el z muestreado).
- `busqueda_verificada`: la respuesta la encuentra una búsqueda sobre el sueño y un verificador la acepta
  (DreamCoder entrena con la solución hallada, no con el programa muestreado: «our dream phase works
  differently from a conventional wake-sleep dream phase», p. 8 de la v1).
- `critico`: un modelo aprendido evalúa el sueño (recompensa o valor predichos). Que haya o no un **valor
  aprendido** que cierre el horizonte se registra en D6.
- `recompensa_tarea`: una evaluación externa o de la tarea decide qué sueños sirven (Behrouz et al., Ec. 5).
- `maestro`: una copia anterior del modelo etiqueta el sueño (destilación).
- `autosupervisada`: verosimilitud, reconstrucción o predicción del propio sueño, sin etiqueta externa.
- `etiqueta_real`: el dato soñado es real guardado y trae su etiqueta original (v2.1).
- `regla_local`: no hay pérdida; los pesos cambian con una regla local (hebbiana, STDP).
- Si se combinan varias, se listan todas (`maestro; recompensa_tarea`).

**D5 · Reestructuración** (sistema). ¿Cambia la **estructura** del modelo en el ciclo de sueño, no solo sus pesos?
- `no`: solo cambian parámetros con gradiente o con una regla local, incluida la depresión sináptica generalizada.
- `refactoriza`: crea piezas reutilizables nuevas a partir de lo aprendido (abstracciones de una biblioteca).
- `comprime`: reduce la descripción sin crear piezas reutilizables nuevas (compresión sintáctica).
- `memoriza`: guarda soluciones enteras como piezas nuevas (baseline Memorize de DreamCoder).
- `expande`: agrega capacidad (expertos, capas, una red más grande que hereda la memoria).
- `poda`: elimina o reinicia piezas.
- Se registra también `objeto`: `generador` o `aprendiz`. En Behrouz et al. el que crece es el aprendiz.

**D6 · Longitud y cierre.**
- `longitud`: `un_paso` (una muestra sin despliegue temporal; también un texto o un programa generado de una
  vez) o `secuencia` (despliegue en el tiempo de un entorno o modelo dinámico).
- `H`: el horizonte o profundidad, copiado tal cual. Los cambios de H **no** son aristas: van como serie (B5).
- `cierre`: `truncado` (se suma solo lo imaginado), `valor_aprendido` (un valor estima lo que viene después
  de H; Dreamer con V_λ) o `na`. Dreamer con valor frente a sin valor es un contraste de D6.cierre.

**D7 · Curación.** ¿Se filtran los sueños antes de entrenar?
- `ninguna`: todo lo soñado se usa.
- `filtro`: solo pasan los sueños que cumplen una señal (rechazo por recompensa, selección por gradiente,
  verificación). Se describe el filtro.

**D8 · Dosis y frecuencia** (serie, no arista). Se copia tal cual con unidades:
- `dosis`: cuánto se sueña (rollouts por estado, proporción real:soñado en el lote, pasos de sueño);
- `frecuencia`: cada cuánto se duerme (tras cada tarea, tras N tareas, cada k pasos).
Si la dosis está definida pero sin valor (un símbolo r sin número), se escribe la definición y «valor no reportado».

**Mediador (no dimensión): `fidelidad`.** Si el paper mide o manipula la calidad de lo soñado (generador
perfecto frente a imperfecto, FID, error del modelo), se registra en un campo aparte de cada variante. Permite
leer los contrastes de D1 (generada frente a real_guardada) como contrastes de fidelidad.

### B3 · Contexto y resultado

**Contexto** (rasgos del problema), codificado por fila. Solo si el paper lo declara o el montaje lo hace
evidente; si no, `?`. Si la fila agrega tareas con rasgos distintos, `mixto`.

| Rasgo | Valores | Criterio operativo |
|---|---|---|
| `dominio` | `rl` / `composicional` / `percepcion` / `continuo` / `lenguaje` / `mixto` | composicional = la tarea pide combinar piezas reutilizables (programas, gramáticas, conceptos) |
| `presupuesto` | `restringido` / `amplio` | restringido si el paper fija un presupuesto de datos o interacciones pequeño y lo presenta como tal |
| `no_estacionario` | `sí` / `no` | la distribución de tareas o datos cambia durante el entrenamiento |
| `n_tareas` | número | en aprendizaje continuo, cuántas tareas se aprenden en secuencia |
| `estocastico` | `sí` / `no` | el entorno o proceso tiene azar relevante **según el paper** |
| `horizonte` | `corto` / `largo` | largo si el paper lo destaca como dificultad |
| `observacion` | `estado` / `imagen` / `simbolica` / `texto` | qué recibe el modelo |

**Resultado:** `eficiencia` (rendimiento a presupuesto fijo; si los presupuestos difieren, se anotan los dos),
`rendimiento_final`, `olvido`, `generalizacion`, `computo`, `otro`.

### B4 · Unidad de evidencia: la fila CMO

Cada comparación numérica relevante se registra como una fila **contexto–mecanismo–resultado**:

- `eje_b`: `sueño` (cambia alguna dimensión D0–D8 o la fidelidad), `vigilia` (solo cambia la vigilia: su
  objetivo, el número de muestras K de inferencia, la actualización wake de q) o `sistema` (algoritmos distintos).
  Los ejes `vigilia` y `sistema` se guardan y se reportan aparte; solo `sueño` entra al mapa.
- `mecanismo`: dimensiones que cambian, de qué valor a cuál (`D1: generada → real_guardada`). Si ninguna D
  cambia pero el paper lo presenta como un cambio del sueño, se describe en texto y se marca `sin_dimension`.
- `contexto`, `tarea`, `resultado_tipo`, `metrica`, `valor_a`, `valor_b`, `direccion`, `ubicacion`: como en la
  Fase 2 general. Los números **impresos dentro de una figura** son cifras (`solo_figura = false`, ubicación
  «Figura k, valores impresos»). Si no hay números, `solo figura` y nunca se leen valores a ojo.
- `tipo`:
  - `ablacion`: mismo algoritmo, cambia **una** dimensión. Apagar el sueño (D0) cuenta como una sola dimensión
    aunque las demás pasen a `na`. Si apagarlo quita además algo de la vigilia (DreamCoder: sin modelo de
    reconocimiento tampoco hay guía de búsqueda), es `ablacion_multiple`;
  - `ablacion_multiple`: mismo algoritmo, cambian varias dimensiones o hay confusores;
  - `control_mismo_generador`: el control usa el mismo generador entrenado igual, pero no sueña (lo usa solo
    para planificar al actuar: PlaNet frente a Dreamer). Es evidencia de D0 con el confusor «uso en línea»;
  - `entre_sistemas`: algoritmos distintos;
  - `afirmacion`: sin experimento (se registra; no entra al mapa).
- `confusores`: lo que cambia además de las dimensiones. En SV, soñar suele añadir actualizaciones de gradiente:
  si el paper no dice que iguala actualizaciones o cómputo, se agrega `actualizaciones_no_igualadas`.
- `control_descrito`: `sí` / `no`. Es `no` si el paper no dice de qué variante parte la ablación (Behrouz et
  al., Tabla 3) o no describe el control.
- `certeza`: `establecido` solo si `tipo = ablacion`, `control_descrito = sí` y no hay confusores relevantes
  (incluido `actualizaciones_no_igualadas`). Todo lo demás es `sugerido`. Las proposiciones nuestras son `conjetura`.
- `mecanismo_declarado`: la explicación del paper de **por qué** funciona, en una frase con su ubicación.
- Recuentos agregados («gana en 16 de 20 tareas») se copian tal cual; las inconsistencias del paper van en `nota`.

### B5 · Reglas del cruce (Fase 3, determinista)

1. **Arista.** Un contraste de `eje_b = sueño` que cambia una sola dimensión categórica (D0–D5, D6.longitud,
   D6.cierre, D7), de x a y, cae en la arista `Dk: x — y`. Es **revisada** si al menos un contraste es
   `establecido`; **dudosa** si solo hay contrastes `sugerido` que la tocan (incluye `ablacion_multiple`,
   `control_mismo_generador` y `entre_sistemas` con esa dimensión entre las que cambian); **no revisada** si
   no hay ninguno.
2. **Series.** H (D6), dosis y frecuencia (D8) y fidelidad no generan aristas: se reportan como series por paper.
3. **Mapa de brechas.** Hay dos matrices: arista × contexto y arista × resultado. Cada celda muestra el número de
   contrastes por certeza, la dirección (cuántos a favor de cada valor) y aparte cuántos son `solo figura`.
4. Un `?` en una dimensión que cambia vuelve el contraste dudoso, nunca revisado.
5. Las filas `sin_dimension` se listan aparte como candidatas a dimensiones nuevas.

---

## Codificaciones de calibración (con lectura y ubicación; detalle en `calibracion/`)

| Algoritmo | Nivel | D1 | D2 | D3 | D4 | D5 | D6 |
|---|---|---|---|---|---|---|---|
| RWS, sueño (Bornschein y Bengio 2015) | nucleo | generada | libre | percibir | causa_conocida | no | un_paso |
| DreamCoder, dreaming (Ellis et al.) | nucleo | mezcla (fantasías + replays) | libre | percibir | busqueda_verificada | refactoriza (generador) | un_paso |
| DreamerV1 (Hafner et al. 2020) | imaginacion | generada | anclado_real | actuar | critico | no | secuencia, cierre valor_aprendido |
| Deep Generative Replay (Shin et al. 2017) | replay_generado | generada | condicionado o libre | recordar; generar | maestro | no | un_paso |
| SRC (Bazhenov et al. 2026) | frontera | ruido | estadistico | recordar | regla_local | no | secuencia (pasos de espigas) |
| Sleep en LLMs (Behrouz et al. 2026), Dreaming | nucleo | generada | anclado_real | incorporar | recompensa_tarea | expande (aprendiz, en la consolidación) | un_paso, D7 filtro |

Los JSON de calibración se codificaron con la v1; en la Fase 2 se recodifican con la v2.

---

## Formato de salida (Fase 2)

`sueno_vigilia/extraccion/<paper_id>.json`: extiende el formato de `extraccion/instrucciones_fase2.md`.

```json
{
  "paper_id": "...", "titulo": "...", "enlace": "...", "version_leida": "...",
  "nivel": "nucleo|imaginacion|replay_generado|replay_real|frontera",
  "condiciones": [
    {"id": "...", "descripcion": "...", "locus": "...", "bits": "111110", "fase": "ambas",
     "rol_locus": "generador", "dudas": {}}
  ],
  "comparaciones": [ "… formato Tarea A, sin cambios …" ],
  "sv": {
    "roles": {"fuente": "...", "aprendiz": ["..."], "vigilia": "...", "ciclo": "..."},
    "variantes": [
      {"id": "...", "descripcion": "...", "D0": "sí",
       "D5": {"valor": "no", "objeto": "na"}, "fidelidad": "",
       "sueños": [{"nombre": "...", "D1": "...", "D2": "...", "D3": ["..."], "D4": ["..."],
                  "D6": {"longitud": "...", "H": "...", "cierre": "..."}, "D7": "...",
                  "D8": {"dosis": "...", "frecuencia": "..."}, "dudas": {}}]}
    ],
    "cmo": [
      {"id": "<paper_id>_m1", "eje_b": "sueño", "a": "<variante>", "b": "<variante>",
       "mecanismo": ["D1: generada → real_guardada"],
       "contexto": {"dominio": "...", "presupuesto": "...", "no_estacionario": "...", "n_tareas": "",
                    "estocastico": "...", "horizonte": "...", "observacion": "..."},
       "tarea": "...", "resultado_tipo": "...", "metrica": "...", "valor_a": "...", "valor_b": "...",
       "direccion": "...", "ubicacion": "...", "solo_figura": false, "tipo": "ablacion",
       "confusores": [], "control_descrito": "sí", "certeza": "establecido",
       "mecanismo_declarado": "", "nota": ""}
    ]
  },
  "notas_generales": ""
}
```

Un paper puede aportar solo a la Tarea A (sin `cmo`), solo a la B (sin `comparaciones`) o a ambas.

---

## Ajustes v2.1 (durante la Fase 2)

- **Apagar uno de varios sueños** (Behrouz et al.: quitar solo Dreaming con la consolidación encendida). Se
  codifica como `D0[<nombre del sueño>]: sí → no` en `mecanismo`. El cruce lo trata como arista de D0, porque
  es la presencia de ese sueño, y lo marca con el nombre. No es `sin_dimension`.
- **D3 `anticipar`** (nuevo valor): el sueño prepara al aprendiz para tareas o situaciones **futuras** que aún no
  vio (transferencia hacia adelante; dream2learn2026). Se distingue de `recordar` (pasado) e `incorporar` (lo reciente).
- **D4 `etiqueta_real`** (nuevo valor): el sueño usa datos reales guardados con su etiqueta original (D1 =
  `real_guardada`; WSCL entrena con CE sobre las etiquetas del conjunto auxiliar).
- **Temperatura o ruido de lo soñado** (τ en World Models; perturbaciones del sueño). Es una manipulación de la
  calidad del sueño: va como `fidelidad: <valor a> → <valor b>` (serie), no como `sin_dimension`.
- **D2 con ruido.** Si D1 = `ruido`, D2 = `estadistico` cuando el ruido se calibra con estadísticas de los
  datos (SRC), y `libre` cuando es ruido puro (control «Noise» de Shin et al.).

## Cambios frente a la v1 (calibración, 22-11-2026)

| Problema detectado | Paper | Cambio |
|---|---|---|
| El replay real quedaba fuera, aunque fuera el control central o parte del sueño | Shin; Ellis | Decisión del usuario: entra si el paper lo presenta como sueño. Nueva **D1 Fuente** y nivel `replay_real` |
| El ruido calibrado no era «generado» ni «real» | Bazhenov; Shin | D1 = `ruido`, D2 = `estadistico`, nivel `frontera` |
| La etiqueta de DreamCoder es una búsqueda verificada, no la causa conocida | Ellis (p. 8) | D4: `busqueda_verificada` |
| No había valor para reglas locales, recompensa de la tarea ni señales mixtas | Bazhenov; Behrouz | D4: `regla_local`, `recompensa_tarea`, lista de valores |
| La abstracción figuraba a la vez como sueño y como D4 | Ellis | No es sueño: va en el ciclo y en D5 |
| La reestructuración era binaria y solo para el generador | Ellis; Behrouz | D5 con tipos y `objeto` |
| La ablación central de Dreamer (con o sin valor) no cambiaba nada | Hafner | D6.cierre |
| Los barridos de H no tenían regla | Hafner | H como serie, no arista |
| No había valor para incorporar conocimiento nuevo | Behrouz | D3: `incorporar` |
| La curación de los sueños no tenía dimensión | Behrouz | **D7 Curación** |
| El número de tareas antes de dormir no tenía casilla | Bazhenov | D8.frecuencia y contexto `n_tareas` |
| La calidad del generador no tenía casilla | Shin | Mediador `fidelidad` |
| La actualización wake de q no tenía regla | Bornschein | Regla «vigilia frente a sueño» y `eje_b = vigilia` |
| PlaNet frente a Dreamer caía como `entre_sistemas` | Hafner | Tipo `control_mismo_generador` |
| Los confusores no reportados y los controles sin describir no tenían regla | Shin; Behrouz | `actualizaciones_no_igualadas` y `control_descrito` |
| Los números impresos en figuras no tenían regla | Bazhenov | Cuentan como cifras |
| Faltaban el dominio de lenguaje y los contextos mixtos | Behrouz; Ellis | `lenguaje`, `texto`, `mixto` |
| Bits de latentes Bernoulli, GAN y bit 6 por dominio | Bornschein; Shin; Ellis | Aclaraciones en la Tarea A |
