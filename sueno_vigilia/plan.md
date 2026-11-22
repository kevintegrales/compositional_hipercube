# Plan · Extensión «Sueño-Vigilia»

Estado: **borrador para aprobar** (Fase 0 aún no empieza). Rige todo lo de `CLAUDE.md`: nada de cifras sin
ubicación, «no encontrado» es válido, etiquetas establecido / sugerido / conjetura, un subagente por unidad,
commit por fase, puntos de control.

## Las dos tareas

**Tarea A: ¿se aplica el paquete de 6 piezas a los algoritmos de sueño-vigilia?**
Pasar los algoritmos SV por la misma máquina del hipercubo: qué vértices ocupan, qué contrastes reportan, y
si el sueño cambia el balance de las piezas. Hipótesis que guían la búsqueda (todas **conjetura**, no
resultados):
- H-A1. La pieza 6 (identidad exacta), que no tiene ningún contraste en el hipercubo general, aparece de forma
  natural en SV simbólico: DreamCoder verifica programas exactamente y deduplica; el *memoised wake-sleep*
  guarda una memoria de latentes discretos.
- H-A2. La pieza 5 (redondeo) pesa más en el sueño, porque soñar es hacer rollouts largos sin datos reales que
  corrijan el error compuesto (cap. II.4 y V).
- H-A3. El wake-sleep original (máquina de Helmholtz) ya era discreto: unidades binarias estocásticas.

**Tarea B: descomponer el sueño-vigilia en sus propias piezas y proponer cuándo conviene.**
La misma idea del capítulo aplicada a otro paquete: «añadir una fase de sueño» probablemente tampoco es una
sola intervención. Se definen piezas del sueño, se buscan los contrastes que las aíslan (p. ej., las
ablaciones de DreamCoder sin sueño de abstracción o sin sueño de fantasías) y, cruzando con rasgos de la
situación (costo de interactuar, no estacionariedad, estructura composicional, azar…), se proponen
situaciones donde el sueño conviene. Toda recomendación es **conjetura** salvo que la respalde un contraste.

## Definición operativa (a aprobar en la Fase 0)

Un algoritmo es **sueño-vigilia (SV)** si tiene:
1. una fase de **vigilia** que usa datos externos (observaciones reales, tareas, interacción con el entorno), y
2. una fase de **sueño** que entrena algún componente con datos **producidos internamente** (muestras del
   modelo generativo, rollouts imaginados, replay reconstruido o reorganización de la memoria) sin pedir datos
   externos nuevos.

Niveles de inclusión (se registran, no se fusionan):
- `nucleo`: el paper lo llama wake-sleep o sueño (Helmholtz, RWS, MWS, DreamCoder, consolidación tipo sueño).
- `imaginacion`: entrena política o valor en rollouts imaginados (Dreamer, World Models, Dyna, MBPO, IRIS).
- `replay`: replay generativo o inspirado en el sueño para aprendizaje continuo.
- Fuera: experience replay de datos reales sin generación ni reorganización (DQN), salvo decisión contraria.

## Borrador de piezas del sueño (Tarea B)

Se fijan en `sueno_vigilia/rubrica_sv.md` en la Fase 0; esto es solo el punto de partida.

| # | Pieza | 0 | 1 |
|---|---|---|---|
| S1 | Fuente del sueño | replay de datos reales guardados | muestras generadas por el modelo |
| S2 | Qué aprende en el sueño | política / valor (decidir) | reconocimiento / inferencia (percibir) |
| S3 | Reorganización | solo entrena con lo soñado | además comprime o reestructura la memoria (abstracción, biblioteca, consolidación) |
| S4 | Horizonte del sueño | muestras de un paso | rollouts de varios pasos |
| S5 | Alternancia | una sola fase offline | ciclos vigilia-sueño repetidos con datos nuevos |

Pendiente decidir si S2 necesita más valores (entrenar el propio generativo) y si hace falta una pieza de
«propósito» (eficiencia de muestras, olvido, amortizar inferencia, abstracción), que quizás es mejor
registrar como rasgo de la situación y no como pieza.

**Rasgos de la situación** (columnas, no bits): costo de cada interacción real, no estacionariedad / olvido,
estructura composicional o simbólica, estocasticidad del entorno, cantidad de datos, horizonte de la tarea.

## Fases

| Fase | Qué se hace | Quién | Salida | Control |
|---|---|---|---|---|
| 0 | Definición de SV, rúbrica de piezas del sueño, campo nuevo `fase` (vigilia / sueño / ambas) por condición, decisiones de alcance | Orquestador (lectura del capítulo y de 3–4 papers canónicos) | `rubrica_sv.md` | **sí** |
| 1 | Corpus SV. Se reutilizan los ~9 papers Dreamer ya extraídos (solo se etiquetan como SV) | 5 subagentes Sonnet, uno por grupo de búsqueda | `corpus_sv.csv`, filas en `logs/busquedas.md` | **sí** |
| 2 | Extracción: 6 bits + piezas del sueño + `fase` + rasgos de la situación, con cifra y ubicación | 1 subagente Sonnet por paper | `extraccion/<id>.json` | no |
| 3 | Cruce determinista: (A) hipercubo del corpus SV frente al general; (B) tabla de contrastes por pieza del sueño | Script sin LLM | `cruce/` | **sí** |
| 4 | Fichas: una por pieza del sueño y una por rasgo de situación; matriz situación × pieza | 1 subagente Sonnet por ficha | `fichas/` | no |
| 5 | Verificación independiente de cada cifra citada, sin ver las fichas | Subagentes Sonnet por lotes | `verificacion.csv` | no |
| 6 | Informe y resumen en palabras sencillas | Orquestador | `informe.md`, `resumen.md` | **sí** |

### Grupos de búsqueda de la Fase 1
1. **Núcleo probabilístico:** máquina de Helmholtz y wake-sleep (Hinton et al. 1995; Dayan et al. 1995),
   reweighted wake-sleep (Bornschein y Bengio 2015), memoised wake-sleep (Hewitt et al. 2020), relación con VAE
   e inferencia amortizada, y sus citantes con ablaciones.
2. **Síntesis de programas y bibliotecas:** DreamCoder (Ellis et al. 2021) y sucesores (LAPS, Stitch, babble y
   afines), buscando ablaciones de sueño.
3. **Imaginación y modelos del mundo:** Dyna, World Models (Ha y Schmidhuber 2018), la familia Dreamer y
   DayDreamer, MBPO, IRIS y STORM. Se priorizan los contrastes con y sin imaginación y los de horizonte de sueño.
4. **Aprendizaje continuo:** replay generativo profundo (Shin et al. 2017), replay inspirado en el cerebro
   (van de Ven et al. 2020), consolidación por replay tipo sueño (Tadros et al. 2022), wake-sleep consolidated
   learning.
5. **Neuroinspirados:** sueños perturbados y adversariales (Deperrois et al. 2022), modelos NREM/REM, replay
   hipocampal y sistemas de aprendizaje complementarios con experimentos computacionales.

Los nombres son **pistas de búsqueda**: cada subagente confirma identificador y ubicación antes de anotar.

## Detalles técnicos

- **Carpeta:** `sueno_vigilia/` con la misma estructura que el proyecto principal. No se toca `extraccion/`
  ni los resultados ya reportados del hipercubo general.
- **Esquema:** el JSON de la Fase 2 agrega campos opcionales (`fase`, `sv_bits`, `situacion`). Se extiende
  `extraccion/validar.py` sin romper los JSON existentes.
- **Script:** `hipercubo/construir.py` hoy lee `extraccion/*.json` fijo; se parametriza el directorio para
  correrlo sobre el corpus SV y sobre la unión, sin cambiar su salida por defecto.
- **Subagentes:** `model: "sonnet"`, en paralelo por tandas de 5–8. Reciben un archivo de instrucciones
  (`instrucciones_faseN.md`), escriben su archivo y devuelven 1–2 líneas. El orquestador solo decide criterios
  y cruza resultados.
- **PDFs:** `papers/` está en `.gitignore` y no sobrevive entre sesiones; se vuelven a bajar cuando hagan falta.

## Decisiones para la Fase 0 (conviene verlas con el profesor)

1. ¿El **experience replay** de datos reales cuenta como sueño, o solo el replay generado o reorganizado?
2. ¿La Tarea B usa piezas binarias (un segundo «cubo», comparable con el primero) o una tabla descriptiva más
   libre? Las piezas binarias permiten detectar ablaciones limpias; la tabla capta mejor la variedad.
3. ¿El foco de «cuándo conviene» es aprendizaje por refuerzo (Dreamer), aprendizaje composicional (DreamCoder,
   el tema del curso), o ambos por igual?
4. Alcance aproximado: 40–80 candidatos y 25–40 incluidos. ¿Es razonable?
