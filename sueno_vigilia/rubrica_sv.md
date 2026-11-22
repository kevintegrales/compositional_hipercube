# Rúbrica · Sueño-Vigilia (Tarea A + Tarea B)

Estado: **borrador v1 (Fase 0)**, antes de la calibración. Plan general en `sueno_vigilia/plan.md`.
Objetivo: que dos codificadores distintos asignen los mismos roles y los mismos valores a la misma condición.
Las codificaciones de ejemplo son **preliminares**: salen de lo que se sabe de cada algoritmo, no de una
lectura con ubicación, y se confirman en la calibración y en la Fase 2.

---

## 0 · Qué es un algoritmo sueño-vigilia (SV)

Un algoritmo es **SV** si cumple las dos condiciones:
1. **Vigilia:** una fase que aprende con datos externos (observaciones, tareas, interacción con el entorno).
2. **Sueño:** una fase que entrena al menos un componente con **datos generados por el propio modelo**: muestras
   de su generativo, rollouts imaginados o programas fantaseados. El sueño no pide datos externos nuevos.

**No es sueño:**
- repetir datos reales guardados (experience replay de DQN, rehearsal con un buffer de ejemplos reales);
- planificar en el momento de actuar sin entrenar nada con lo imaginado (MPC puro, búsqueda solo en inferencia);
- aumentar datos con transformaciones fijas (recortes, ruido) que no salen de un modelo aprendido.

**Casos frontera y decisión.**
- *Reorganización offline sin generar datos* (el sueño de abstracción de DreamCoder refactoriza los programas
  encontrados en la vigilia). **Decisión:** no basta por sí sola para que el algoritmo sea SV, pero si el
  algoritmo ya es SV, se codifica en la dimensión D4 de su ciclo. Se anota en `dudas`.
- *Objetivos de búsqueda calculados con el modelo en estados reales* (MuZero entrena su política con los
  resultados de MCTS sobre el modelo aprendido). Lo imaginado sí entrena al aprendiz, así que **cuenta como
  SV**, con nivel `frontera`, D1 = `anclado_real` y D5 = profundidad de la búsqueda.
- *Mezcla de datos reales y soñados en el mismo lote* (MBPO, replay generativo con datos nuevos). Cuenta como
  SV; la proporción se registra en D6.

**Niveles** (campo `nivel`; se registra, no se fusiona):
`nucleo` (el paper lo llama wake-sleep, sueño o fantasía) · `imaginacion` (política o valor entrenados con
rollouts imaginados) · `replay_generado` (aprendizaje continuo con muestras de un generativo) · `frontera`.

---

## Tarea A · Seis bits

Se usa **`rubrica/rubrica.md` sin cambios**: los 6 bits, la Regla 0 del locus, la Regla 0b de los ejes y las
reglas del cruce. Solo se agrega un campo por condición:

- `fase`: `vigilia` si el locus se produce y se usa solo con datos reales; `sueño` si se usa al generar o
  consumir lo soñado; `ambas` si es el mismo locus en las dos fases (lo típico: el estado latente de Dreamer).

Y uno opcional:
- `rol_locus`: a qué rol de la Tarea B pertenece el locus (`generador`, `sueño`, `aprendiz`). Sirve para
  comparar locus entre papers sin cambiar la rúbrica de bits.

---

## Tarea B · Roles fijos y dimensiones

### Principio
Se codifica la **función** de cada parte, no el objeto que la implementa. Los roles existen en todo algoritmo
SV por definición, así que nadie tiene que elegir qué mirar: solo identificar quién cumple cada rol.

### B1 · Roles

| Rol | Definición operativa |
|---|---|
| **Generador** | El componente que produce los sueños: lo que se muestrea o se despliega en el sueño. |
| **Sueño** | El dato que produce el generador y que consume el aprendiz: una muestra, una trayectoria, un programa con su salida. |
| **Aprendiz** | Cada componente cuyos parámetros se actualizan con pérdidas calculadas sobre sueños. Si hay varios, se listan todos. |
| **Vigilia** | Lo que se actualiza con datos externos (normalmente el generador; a veces también el aprendiz). |
| **Ciclo** | Cómo se alternan vigilia y sueño: el orden y cuántas veces se repite. |

Reglas:
- **Varios sueños.** Si el algoritmo tiene más de una fase de sueño con aprendices distintos (DreamCoder:
  sueño de abstracción y sueño de fantasías), cada una se codifica como un **sueño** propio (`sueños: [...]`),
  con sus dimensiones.
- **Rol vacío.** Si un rol no se puede identificar en el texto: `?` con la razón en `dudas`. Si el algoritmo
  no tiene sueño (la condición de control de una ablación D0), los roles del sueño son `na`.
- **Mismo componente en dos roles.** Se permite (el generador también puede ser aprendiz en el replay
  generativo); se anota.

### B2 · Dimensiones de cada sueño

Se codifican **por sueño**. Valores permitidos: los listados, `?` (el paper no permite decidir; la duda va en
`dudas`) o `na` (no aplica).

**D0 · Hay sueño.** `no` / `sí`. Una condición con `D0 = no` es el control de una ablación «sin sueño» (mismo
algoritmo con la fase de sueño apagada). Si el control es otro algoritmo, se codifica igual, pero el contraste
es una comparación entre sistemas (ver B4).

**D1 · Ancla del sueño.** ¿De dónde parte cada sueño?
- `libre`: del prior del generador, sin partir de ningún dato real (Helmholtz, fantasías de DreamCoder).
- `condicionado`: de una etiqueta, tarea o clase, pero no de un ejemplo real concreto (replay generativo condicionado a la clase).
- `anclado_real`: de un estado o ejemplo real, inferido de la vigilia (Dreamer imagina desde estados posteriores de datos reales; MBPO).
- `mezcla`: combina dos de los anteriores en el mismo sueño (se dice cuáles).

**D2 · Función del aprendiz.** ¿Para qué se entrena con el sueño? Puede tener varios valores, uno por aprendiz.
- `percibir`: inferencia o reconocimiento amortizado; aprende a mapear datos a causas (red de reconocimiento).
- `actuar`: política, valor o modelo de recompensa usados para decidir.
- `recordar`: los sueños reemplazan datos antiguos para evitar el olvido (aprendizaje continuo).
- `generar`: el generador se entrena con sus propios sueños (autodestilación, consolidación del generativo).
- Caso dudoso: en el replay generativo el mismo sueño entrena al clasificador (`recordar`) y al generador
  nuevo (`generar`). Se listan los dos.

**D3 · Fuente de la etiqueta.** ¿Contra qué se compara lo que el aprendiz produce sobre el sueño?
- `causa_conocida`: el sueño trae su respuesta exacta porque se conoce lo que lo generó (el z muestreado en
  Helmholtz; el programa fantaseado en DreamCoder).
- `critico`: un modelo aprendido evalúa el sueño (recompensa y valor predichos en Dreamer); puede equivocarse.
- `maestro`: una copia anterior del modelo etiqueta el sueño (destilación en el replay generativo).
- `sin_etiqueta`: el objetivo no usa etiqueta (máxima verosimilitud o reconstrucción sobre el sueño).

**D4 · Reestructuración del generador.** ¿El generador cambia de **estructura** en el ciclo de sueño?
- `no`: solo cambian sus parámetros (o no cambia).
- `sí`: se agregan, fusionan o comprimen piezas reutilizables (nuevas primitivas de una biblioteca,
  consolidación que reorganiza la memoria). Se describe el mecanismo.
- Entrenar los pesos con gradiente **no** cuenta como reestructuración.

**D5 · Longitud del sueño.**
- `un_paso`: cada sueño es una muestra sin despliegue temporal (también un programa o una muestra jerárquica).
- `secuencia`: el sueño se despliega en el tiempo; se anota el horizonte H tal cual lo reporta el paper
  (p. ej. `secuencia (H=15)`). Para búsquedas, H = profundidad.

**D6 · Dosis.** Cuánto se sueña respecto de lo que se vive, **copiado tal cual** con unidades (p. ej.
«5 rollouts por estado real», «proporción real:soñado 1:4 en el lote», «n fantasías por ciclo»). No se
convierte a un número común si el paper no lo hace. Una comparación que solo cambia la dosis es un contraste
de D6.

### B3 · Contexto y resultado

**Contexto** (rasgos del problema). Se codifican por experimento, **solo si el paper lo declara o el montaje
lo hace evidente**; si no, `?`.

| Rasgo | Valores | Criterio operativo |
|---|---|---|
| `dominio` | `rl` / `composicional` / `percepcion` / `continuo` | composicional = la tarea pide combinar piezas reutilizables (programas, gramáticas, conceptos) |
| `presupuesto` | `restringido` / `amplio` | restringido si el paper fija un presupuesto de datos o interacciones pequeño (Atari 100k, pocas tareas o ejemplos) y lo presenta como tal |
| `no_estacionario` | `sí` / `no` | la distribución de tareas o datos cambia durante el entrenamiento |
| `estocastico` | `sí` / `no` | el entorno o el proceso generador tiene azar relevante según el paper |
| `horizonte` | `corto` / `largo` | largo si el paper lo destaca como dificultad (recompensas dispersas o diferidas, programas profundos) |
| `observacion` | `estado` / `imagen` / `simbolica` | qué recibe el modelo |

**Resultado** (qué mide la comparación): `eficiencia` (rendimiento a presupuesto fijo), `rendimiento_final`,
`olvido`, `generalizacion` (fuera de distribución o tareas nuevas), `computo` (tiempo o costo), `otro`.

### B4 · Unidad de evidencia: la fila CMO

Cada comparación numérica del paper que toca alguna dimensión se registra como una fila
**contexto–mecanismo–resultado**:

- `mecanismo`: qué dimensiones cambian entre `a` y `b` y de qué valor a qué valor (p. ej. `D1: libre → anclado_real`).
- `contexto`: los rasgos B3 del experimento.
- `resultado`: tipo B3, métrica, `valor_a` y `valor_b` copiados tal cual, dirección (`a mejor que b`,
  `b mejor que a`, `a ≈ b`, `mixto`) y ubicación exacta (tabla, figura o sección). Las figuras sin cifras
  siguen la regla de la Fase 2 general: `solo figura`, sin leer valores a ojo.
- `tipo`:
  - `ablacion`: mismo algoritmo, cambia **una** dimensión, sin confusores relevantes;
  - `ablacion_multiple`: mismo algoritmo, cambian varias dimensiones o hay confusores;
  - `entre_sistemas`: algoritmos distintos;
  - `afirmacion`: el paper lo afirma sin experimento (se registra; no entra al mapa).
- `confusores`: lo que cambia además de las dimensiones (cómputo total, número de actualizaciones, tamaño,
  hiperparámetros). **Importante en SV:** soñar más suele significar más actualizaciones de gradiente. Si el
  control no iguala el número de actualizaciones, va como confusor.
- `certeza`: `establecido` solo para `ablacion` sin confusores relevantes; `sugerido` para `ablacion_multiple`
  y `entre_sistemas`. Las proposiciones nuestras son `conjetura`.
- `mecanismo_declarado`: si el paper explica **por qué** funciona, la explicación en una frase con su ubicación.
  Es la «M» explícita de la síntesis realista y se distingue del cambio de dimensión observado.

### B5 · Reglas del cruce (Fase 3, determinista)

1. **Arista de una dimensión.** Un contraste con `tipo = ablacion` que cambia una sola dimensión, de x a y,
   cae en la arista `Dk: x — y`. Es **revisada** si al menos un contraste es `establecido`, **dudosa** si
   solo hay contrastes `sugerido` que tocan esa dimensión (incluye `ablacion_multiple` y `entre_sistemas`),
   y **no revisada** si no hay ninguno.
2. **Mapa de brechas.** Hay dos matrices: dimensión-arista × contexto y dimensión-arista × resultado. Cada celda
   tiene el número de contrastes por certeza y la dirección (cuántos a favor de cada valor).
3. **D6** no genera aristas: se reporta como serie (dosis frente a resultado) por paper.
4. Un valor `?` en una dimensión que cambia vuelve el contraste dudoso, nunca revisado.

---

## Codificaciones preliminares (para calibrar; se confirman leyendo)

| Algoritmo | Nivel | Generador | Aprendiz | D1 | D2 | D3 | D4 | D5 |
|---|---|---|---|---|---|---|---|---|
| Wake-sleep / máquina de Helmholtz | nucleo | red generativa | red de reconocimiento | libre | percibir | causa_conocida | no | un_paso |
| DreamCoder, sueño de fantasías | nucleo | biblioteca + gramática | red de reconocimiento | libre | percibir | causa_conocida | sí (ver abajo) | un_paso |
| DreamCoder, abstracción | nucleo | (no genera) | biblioteca | na | generar | sin_etiqueta | sí | na |
| Dreamer (V1–V3) | imaginacion | modelo del mundo | actor y crítico | anclado_real | actuar | critico | no | secuencia (H=15) |
| Replay generativo profundo | replay_generado | generativo anterior | clasificador y generativo nuevos | condicionado o libre | recordar; generar | maestro | no | un_paso |
| MuZero (Hamrick et al.) | frontera | modelo aprendido + MCTS | política y valor | anclado_real | actuar | critico | no | secuencia (H = profundidad) |

Notas de calibración:
- En DreamCoder, el D4 de las fantasías depende de cómo se defina el ciclo: la biblioteca que genera las
  fantasías se reestructura en otra fase del mismo ciclo. **Decisión provisional:** D4 se codifica en el sueño
  donde ocurre la reestructuración (abstracción), y las fantasías llevan `D4 = no`. Se revisa en la calibración.
- En Dreamer la vigilia entrena el modelo del mundo y el sueño entrena al actor-crítico: el aprendiz del sueño
  no es el generador, como en Helmholtz, pero D2 difiere (`actuar` frente a `percibir`).

---

## Formato de salida (Fase 2)

`sueno_vigilia/extraccion/<paper_id>.json`: extiende el formato de `extraccion/instrucciones_fase2.md`.

```json
{
  "paper_id": "...", "titulo": "...", "enlace": "...", "version_leida": "...",
  "nivel": "nucleo|imaginacion|replay_generado|frontera",
  "condiciones": [
    {"id": "...", "descripcion": "...", "locus": "...", "bits": "111110", "fase": "ambas",
     "rol_locus": "generador", "dudas": {}}
  ],
  "comparaciones": [ "… formato Tarea A, sin cambios …" ],
  "sv": {
    "roles": {"generador": "...", "aprendiz": ["..."], "vigilia": "...", "ciclo": "..."},
    "variantes": [
      {"id": "...", "descripcion": "...",
       "sueños": [{"nombre": "...", "D0": "sí", "D1": "...", "D2": ["..."], "D3": "...",
                  "D4": "...", "D5": "...", "D6": "...", "dudas": {}}]}
    ],
    "cmo": [
      {"id": "<paper_id>_m1", "a": "<variante>", "b": "<variante>", "mecanismo": ["D1: libre → anclado_real"],
       "contexto": {"dominio": "...", "presupuesto": "...", "no_estacionario": "...", "estocastico": "...",
                    "horizonte": "...", "observacion": "..."},
       "tarea": "...", "resultado_tipo": "...", "metrica": "...", "valor_a": "...", "valor_b": "...",
       "direccion": "...", "ubicacion": "...", "solo_figura": false, "tipo": "ablacion",
       "confusores": [], "certeza": "establecido", "mecanismo_declarado": "", "nota": ""}
    ]
  },
  "notas_generales": ""
}
```

Un paper puede aportar solo a la Tarea A (sin `cmo`), solo a la B (sin `comparaciones`) o a ambas.
