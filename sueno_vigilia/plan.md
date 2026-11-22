# Plan · Extensión «Sueño-Vigilia»

Estado: **v2, metodología de la Tarea B para aprobar**. Rige todo lo de `CLAUDE.md`: nada de cifras sin
ubicación, «no encontrado» es válido, etiquetas establecido / sugerido / conjetura, un subagente por unidad,
commit por fase, puntos de control.

## Decisiones ya tomadas (punto de control previo)

1. El sueño incluye el replay generado y, si el paper lo presenta como sueño-vigilia, también el replay de datos
   reales; la dimensión D1 (fuente) los distingue. El foco está en algoritmos como Dreamer y DreamCoder.
2. La Tarea B usa una **metodología nueva, sin locus** (ver más abajo).
3. «Cuándo conviene» cubre por igual **aprendizaje por refuerzo** y **aprendizaje composicional**.
4. Alcance: 40–80 candidatos y 25–40 papers incluidos.

## Definición operativa de sueño-vigilia (SV)

Un algoritmo es SV si tiene:
1. una fase de **vigilia**, que aprende con datos externos (observaciones, tareas, interacción), y
2. una fase de **sueño**, offline, que entrena algún componente con datos generados por el propio modelo o,
   si el paper la presenta como sueño, con datos reales guardados que se repiten.

La definición operativa completa está en `rubrica_sv.md` (sección 0). Quedan fuera el experience replay sin
encuadre de sueño (DQN) y los métodos que solo planifican al actuar (MPC puro), salvo como controles. Los casos en la frontera se anotan con su motivo.

---

## Tarea A · ¿Se aplica el paquete de 6 piezas?

Sin cambios de método: se usan la rúbrica de 6 bits y el locus, igual que en el hipercubo general.
Se agrega el campo `fase` (vigilia / sueño / ambas), que dice en qué fase se usa la condición codificada.
Hipótesis que guían la búsqueda (todas **conjetura**):
- H-A1. La pieza 6 (identidad exacta) aparece en el SV simbólico: DreamCoder verifica programas de forma exacta.
- H-A2. La pieza 5 (redondeo) pesa más en el sueño, donde los rollouts largos no tienen datos reales que
  corrijan el error compuesto.
- H-A3. El wake-sleep original ya era discreto: unidades binarias estocásticas.

Opcional, si sirve: los roles fijos de la Tarea B (abajo) pueden usarse para decir de qué rol es el locus, y
así hacer comparables los locus entre papers.

---

## Tarea B · Metodología: roles fijos + configuraciones contexto-mecanismo-resultado

### Por qué no el locus
El locus pide a quien codifica elegir *qué objeto* mirar (un vector latente, un programa, una acción), y ese
objeto cambia de paper en paper aunque la característica sea la misma. La Tarea B cambia la pregunta: se
codifica la **función** que cumple cada parte del algoritmo, no el objeto que la implementa. Todo algoritmo SV
llena los mismos casilleros, así que la misma característica se codifica igual en Helmholtz (latente binario)
que en DreamCoder (programa).

### Base en métodos existentes (referencias a confirmar en la Fase 0 y registrar en `logs/busquedas.md`)
- **Síntesis realista** (Pawson y Tilley; estándares RAMESES): en vez de preguntar «¿funciona?», pregunta
  «¿qué funciona, para quién y en qué circunstancias?» y extrae configuraciones **Contexto–Mecanismo–Resultado
  (CMO)**. Es justo la pregunta de «en qué situaciones conviene».
- **Mapas de brechas de evidencia** (*evidence gap maps*, Campbell / 3ie): una matriz intervención × resultado
  donde cada celda muestra cuánta evidencia hay y de qué calidad. Cumple el papel que el hipercubo cumplía en
  la Tarea A: hace visible lo que no se ha probado.
- **Taxonomías de diseño en RL basado en modelos** (p. ej. Moerland et al., *Model-based RL: A Survey*;
  Hamrick et al. 2021, *On the role of planning in model-based deep RL*): descomponen la integración entre
  planificar y aprender en dimensiones funcionales y las ablacionan. Sirven para calibrar las dimensiones.

### Paso 1 · Roles fijos (presentes en todo algoritmo SV por definición)

| Rol | Pregunta | Dreamer | DreamCoder | Helmholtz |
|---|---|---|---|---|
| **Generador** | ¿qué produce los sueños? | modelo del mundo (RSSM) | biblioteca + gramática | red generativa |
| **Sueño** | ¿qué dato se produce? | trayectoria imaginada | programa + su salida | muestra (z, x) |
| **Aprendiz** | ¿qué se entrena con el sueño? | actor y crítico | red de reconocimiento | red de reconocimiento |
| **Vigilia** | ¿qué se aprende con datos reales? | modelo del mundo | búsqueda de programas | red generativa |

Las codificaciones de la tabla son **preliminares** y se confirman leyendo los papers.

### Paso 2 · Dimensiones del sueño (definidas sobre los roles)

| # | Dimensión | Valores |
|---|---|---|
| D0 | Hay sueño | no / sí (la ablación más básica) |
| D1 | Ancla del sueño | fantasía libre desde el prior / parte de un estado real / mezcla |
| D2 | Función del aprendiz | percibir (inferencia amortizada) / actuar (política, valor) / recordar (evitar olvido) / reorganizar el generador |
| D3 | De dónde sale la etiqueta del sueño | la trae gratis (se sabe qué lo generó) / la da un crítico aprendido / la da una versión anterior del modelo |
| D4 | Reestructuración | el generador no cambia en el sueño / se comprime o abstrae (biblioteca, consolidación) |
| D5 | Longitud del sueño | un paso / secuencia (se anota el horizonte) |
| D6 | Dosis | proporción sueño:vigilia, como número (no se binariza) |

D0–D5 son categóricas y no binarias a propósito: forzarlas a 0/1 escondería casos. Una **ablación limpia**
sigue siendo un contraste que cambia una sola dimensión, sin otros confusores.

### Paso 3 · Contextos y resultados (columnas de la evidencia)
- **Contextos** (rasgos del problema): costo de cada interacción real, no estacionariedad, estructura
  composicional o simbólica, estocasticidad, escasez de datos, horizonte de la tarea, dominio (RL / composicional).
- **Resultados:** eficiencia de muestras, rendimiento final, olvido, generalización fuera de distribución,
  costo de cómputo.

### Paso 4 · Unidad de evidencia: la configuración CMO
De cada paper se extraen filas del tipo: *en el contexto C, cambiar la dimensión D de x a y produce el resultado
O (cifra, ubicación)*. Cada fila lleva un tipo: **ablación** (mismo algoritmo, cambia una dimensión),
**comparación entre sistemas** (cambian varias) o **afirmación sin experimento**. La certeza sale del tipo:
ablación limpia → establecido; las demás → sugerido; las nuestras → conjetura.

### Paso 5 · Síntesis
1. **Mapa de brechas** dimensión × contexto (y dimensión × resultado): cada celda muestra el número de
   contrastes, la certeza y la dirección. Lo construye un script determinista.
2. **Proposiciones de situación**: «conviene soñar con D = y cuando C, porque M», cada una con su evidencia y
   su etiqueta. Las celdas vacías se reportan como preguntas abiertas, no se rellenan.
3. **RL frente a composicional**: se compara si las mismas dimensiones ayudan en ambos dominios.

---

## Fases

| Fase | Qué se hace | Quién | Salida | Control |
|---|---|---|---|---|
| 0 | Rúbrica de roles y dimensiones (definiciones, casos dudosos, codificación de 3–4 papers canónicos para calibrar); confirmar las referencias metodológicas | Orquestador | `rubrica_sv.md` | **sí** |
| 1 | Corpus SV en 5 grupos de búsqueda; se reutilizan los ~9 papers Dreamer ya leídos | 5 subagentes Sonnet | `corpus_sv.csv`, filas en `logs/busquedas.md` | **sí** |
| 2 | Extracción de un solo JSON por paper: condiciones con 6 bits y `fase` (Tarea A) + roles, dimensiones y filas CMO (Tarea B) | 1 subagente Sonnet por paper | `extraccion/<id>.json` | no |
| 3 | Cruce determinista: hipercubo SV (A) y mapa de brechas (B) | Script sin LLM | `cruce/` | **sí** |
| 4 | Fichas: una por dimensión y una por contexto | 1 subagente Sonnet por ficha | `fichas/` | no |
| 5 | Verificación independiente de cada cifra citada | Subagentes Sonnet por lotes | `verificacion.csv` | no |
| 6 | Informe y resumen en palabras sencillas | Orquestador | `informe.md`, `resumen.md` | **sí** |

### Grupos de búsqueda de la Fase 1
1. **Wake-sleep probabilístico:** máquina de Helmholtz, reweighted wake-sleep, memoised wake-sleep, inferencia
   amortizada, y los papers que los citan con ablaciones.
2. **Síntesis de programas y bibliotecas:** DreamCoder y sucesores, buscando ablaciones del sueño.
3. **Imaginación:** Dyna, World Models, la familia Dreamer y DayDreamer, MBPO, IRIS y STORM, priorizando los
   contrastes con y sin imaginación y los de horizonte.
4. **Aprendizaje continuo con replay generado:** deep generative replay, brain-inspired replay, consolidación
   tipo sueño.
5. **Neuroinspirados:** sueños perturbados y adversariales, modelos NREM/REM, sistemas de aprendizaje
   complementarios con experimentos computacionales.

**Papers obligatorios** (entregados por el usuario; entran al corpus sin pasar por la búsqueda, y sus
referencias y citantes se usan como semilla de los grupos 4 y 5):
- Bazhenov, Delanois y Krishnan (2026), *Not Just After One: Sleep-Inspired Replay Prevents Catastrophic
  Forgetting After Sequential Tasks*, arXiv:2606.08447.
- Behrouz, Hashemi, Javanmard y Mirrokni (2026), *Language Models Need Sleep: Learning to Self-Modify and
  Consolidate Memories*, arXiv:2606.03979.

Los nombres son **pistas de búsqueda**: cada subagente confirma identificador y ubicación antes de anotar.

## Grafos interactivos (al cierre de la Fase 3, y de nuevo tras la Fase 5)
- **Tarea A · `hipercubo/grafo.html` actualizado.** Se regenera con `hipercubo/grafo_web.py` (no se edita
  el HTML a mano) sobre la unión del corpus general y el SV. Se agrega un filtro «todos / solo SV / solo
  general» y, para SV, la `fase` (vigilia / sueño) de cada contraste. Se conservan el diseño, la leyenda, el
  glosario y el modo oscuro.
- **Tarea B · `sueno_vigilia/cruce/grafo.html` nuevo, del mismo estilo.** Hay un nodo por valor de cada
  dimensión (D0–D5) y una arista por contraste entre dos valores de la misma dimensión, coloreada como en el
  hipercubo: revisada (ablación limpia), dudosa (con confusores) o no revisada. Tiene filtros por contexto y
  por dominio (RL / composicional), y al hacer clic muestra las filas CMO con cifra y ubicación. Lo genera un
  script determinista (`sueno_vigilia/cruce/grafo_web.py`) que reutiliza la plantilla del hipercubo.

## Detalles técnicos
- **Carpeta:** `sueno_vigilia/`, con la misma estructura que el proyecto. No se tocan `extraccion/` ni los
  resultados ya reportados del hipercubo general.
- **Validador:** el JSON extiende el formato de la Fase 2 con `fase`, `roles`, `dimensiones` y `cmo`. Se
  escribe `sueno_vigilia/validar.py`, que reutiliza el validador actual para la parte de los bits.
- **Script:** `hipercubo/construir.py` hoy lee `extraccion/*.json` fijo; se parametriza el directorio sin
  cambiar su salida por defecto.
- **Subagentes:** `model: "sonnet"`, en paralelo por tandas de 5–8. Cada uno recibe `instrucciones_faseN.md`,
  escribe su archivo y devuelve 1–2 líneas.
- **PDFs:** `papers/` está en `.gitignore` y se vuelve a bajar cuando haga falta.
