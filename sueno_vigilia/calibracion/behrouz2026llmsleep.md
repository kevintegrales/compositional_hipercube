# Calibración · behrouz2026llmsleep (arXiv 2606.03979 v2)

Extracción: `sueno_vigilia/extraccion/behrouz2026llmsleep.json` (17 filas CMO, 4 de ellas solo figura o de cómputo; 2 condiciones de la Tarea A; 0 comparaciones de la Tarea A).

## Contraste con las codificaciones preliminares

La tabla preliminar no incluye este paper. Los vecinos más cercanos y lo que confirmo o corrijo:

- **Consolidación (Knowledge Seeding, Sec. 3.3) frente a «Replay generativo profundo».** Confirmo `D3 = maestro` (logits del maestro, Sec. 3.3), `D5 = un_paso` (con duda) y `D2 = recordar; generar`. Corrijo `D1`: en Shin et al. es `libre` o `condicionado`; aquí el paper no dice de dónde salen los prompts `x` del dataset `D` («sampling from the teacher», Sec. 3.3), así que queda `?`.
- **D4 de la consolidación = `sí`** (Secs. 3.2-3.3: se añade un experto low-rank y se reinician los del bloque emisor). Es el único caso del corpus donde un sueño que sí genera datos también reestructura. La preliminar de DreamCoder separaba ambas cosas en dos sueños distintos; aquí están en el mismo sueño.
- **Respuesta a la pregunta del encargo.** La etapa 1 **sí genera datos**: el maestro muestrea el dataset `D` y el estudiante aporta una fracción `λ` de muestras on-policy (Sec. 3.3); el paper llama «dreams» a los datos del maestro (Learning to Imitate). No es solo destilación sobre logits. Y es D4 = `sí` solo si se acepta la lectura de Problema 1.
- **Dreaming (Sec. 3.4)** no tiene análogo preliminar. Codificado `D1 = anclado_real`, `D2 = generar`, `D3 = ?`, `D4 = no`, `D5 = un_paso`. Difiere de DreamCoder en D1 (aquí parte de un pasaje real).
- **Ablaciones que apagan etapas o cambian dosis.** Apagar Dreaming: Tabla 3, «removing Dreaming» (35.7 | 36.2 frente a 48.1 | 44.3 y 48.9 | 46.2). Apagar la expansión: Tabla 1, «w/o Expansion» (AIME-24/25, HMMT-25: 78.2 | 67.9 | 44.9 frente a 79.2 | 69.0 | 46.1). **No hay ablación que apague solo la consolidación (KS) con Dreaming encendido.** Dosis: solo en figuras (Fig. 4 y 5, número de etapas de consolidación), sin cifras.
- **Tarea A.** Locus discreto relevante: tokens de texto de los sueños (`tokens_texto`, sin etiqueta en la rúbrica; la Regla 0 pide uno concreto y lo dejé así). Bits `?1?110` (KS) y `?1111?` (Dreaming). **Ninguna comparación del paper cambia bits con evidencia**: todas las ablaciones cambian D0, D3, D4 o D6, no las piezas del locus. El experto aleatorio (Tabla 3) toca un locus discreto (índice de experto del router) pero el paper no da el número de expertos ni la regla del router; no lo codifico.
- Erratas del paper que afectan la ubicación: la Sec. 4.2 cita «Figure 1» para la ablación de consolidación, que está en la Tabla 1; la Sec. 4.1 remite a la Tabla 2 para razonamiento, pero las ablaciones aparecen en la Tabla 1. En la Tabla 1, «Sleep» de Qwen3-8B (79.2 | 69.0 | 46.1) coincide con la fila de la Tabla 2.

## Problemas de la rúbrica

1. **D4 define el cambio en el generador, pero aquí cambia el aprendiz.** En Sec. 3.3 el estudiante (con experto nuevo) pasa a ser el modelo; el generador del sueño es el maestro, sin cambio. Además la rúbrica pide «piezas reutilizables», y aquí lo que se agrega es capacidad (experto low-rank) y se reinicia otra (pruning). Opciones: `sí` (consolidación que reorganiza memoria) o `no` (solo cambian parámetros). Elegí `sí`, con duda, porque la definición menciona «consolidación que reorganiza la memoria» y el modelo resultante cambia de estructura. Propongo que D4 se codifique sobre «el modelo que genera en el siguiente ciclo».
2. **D1: condicionado frente a anclado_real, y prompts sin origen.** Dreaming parte de un contexto `C` (Sec. 3.4: «generating m ≥ 1 dreams with having C in context»), que es un documento real concreto: elegí `anclado_real` (la alternativa era `condicionado`) y añadí que el experto aleatorio introduce ruido, sin pasar a `mezcla`. Para KS, el paper no dice de dónde salen los `x`: `?`. Además la definición de sueño (sección 0 de la rúbrica: «no pide datos externos nuevos») choca con Dreaming, que consume pasajes nuevos externos en la Tabla 3 (n=200 pasajes).
3. **D3 no tiene valor para recompensa de tarea ni para señales mixtas.** Dreaming se premia con 1 si el modelo ajustado mejora en la tarea `τ` (Ec. 5): no es crítico aprendido, ni maestro, ni causa conocida. Lo dejé `?`. En KS se combinan logits del maestro y recompensa de imitación (Ec. 3-4: modelo de recompensa congelado más Levenshtein): elegí `maestro` y anoté la mezcla. Las filas «- Imitation Learning» y «- Semantic Reward» (Tabla 1) cambian esa composición, que no es un cambio de valor de D3: las codifiqué como `ablacion` con mecanismo descrito en texto. Propongo un valor `recompensa_tarea` y permitir `D3` compuesto.
4. **D5 no distingue texto autoregresivo de despliegue temporal.** Un sueño es una secuencia de tokens generada token a token; el paper no reporta longitud. La regla dice «un programa o una muestra jerárquica» → `un_paso`. Elegí `un_paso` (la alternativa `secuencia` exigiría un H que no existe). Falta decir cómo tratar texto largo (cadenas de razonamiento).
5. **Falta una dimensión para la curación y generación del sueño.** «removing gradient-based selection», «removing random expert» (Tabla 3, Sec. 3.4) y el rechazo de sueños (ReST^EM; 60 muestreados, 15 retenidos en ARC, App. B.3) no mueven D0-D6. Los registré con `mecanismo: []` y tipo `ablacion`; la regla B5 los deja fuera del mapa. Si son frecuentes en otros papers de LLM, conviene una D7 «Curación del sueño» (ninguna / filtro por señal / aleatoria).
6. **Referencia ambigua y controles sin describir.** En la Tabla 3 los «removing …» no dicen si parten de Sleep (Transformer) o de four-level; la dirección cambia: «removing gradient-based selection» en CPT da 45.2, mayor que 44.3 (Transformer) y menor que 46.2 (four-level). Tampoco se describe qué se hace en «w/o Expansion» ni en «Fine-tuned Model with No Dreaming». La regla de certeza solo dice `establecido` si no hay confusores relevantes; no cubre el control mal descrito. Elegí `sugerido` para todos y `a` = variante base no especificada. Propongo un campo `control_descrito: sí/no` y que `no` baje a `sugerido`. Ninguna fila de la Tabla 1 ni la 3 trae intervalos o semillas (average@16 es promedio sobre muestras); la rúbrica tampoco pide registrarlo.
7. **D2 para incorporar conocimiento nuevo.** `recordar` se define como evitar el olvido, `generar` como autodestilación. En Dreaming, el SFT interno sobre el sueño incorpora conocimiento nuevo; el generador se entrena con ReST^EM. Elegí `generar` para ambos (no encaja `recordar` porque no reemplaza datos viejos). En KS puse `recordar; generar` por la Sec. 3.3 (olvido catastrófico y imitación). Falta un valor `incorporar`.
8. **Contexto B3 sin dominio de lenguaje; dosis y arquitectura confundidas.** `dominio` solo admite `rl/composicional/percepcion/continuo`; texto y razonamiento matemático no caben (usé `?`; ARC lo puse `composicional` por lectura nuestra). Además, el número de niveles de memoria (Hope-k, Tabla 3 «four-level», Fig. 4 y 5) es dosis de consolidación y arquitectura a la vez (cambian parámetros totales): lo registré como D6 con `ablacion_multiple`.

## Contrastes del paper útiles para la Tarea B

| id CMO | Dimensión | Tipo |
|---|---|---|
| behrouz2026llmsleep_m1 | D0 (Dreaming) sí → no | ablacion (certeza sugerido; base ambigua) |
| behrouz2026llmsleep_m9 | D4 sí → no (w/o Expansion) | ablacion |
| behrouz2026llmsleep_m10 | D4 no → sí (OPSD + Expansion) | ablacion |
| behrouz2026llmsleep_m7, m8 | D3 compuesto (sin imitación; sin recompensa semántica) | ablacion |
| behrouz2026llmsleep_m5, m15, m16 | D6 (niveles/etapas de consolidación) | ablacion_multiple (m15, m16 solo figura) |
| behrouz2026llmsleep_m2, m3 | ninguna (curación del sueño) | ablacion |
| behrouz2026llmsleep_m4, m11, m12, m13, m17 | D0, D4 | entre_sistemas |
| behrouz2026llmsleep_m6, m14 | D0 | ablacion_multiple (m6 conjetura; m14 solo figura) |

## Log

| 2026-11-22 | SV-0 | papers/behrouz2026llmsleep.pdf y .txt (ya existían, no se bajó) | leído con grep (ablat, without, dream, Table, Figure) y secciones 3.2-3.4, 4.1-4.2, App. B | sí |
| 2026-11-22 | SV-0 | sueno_vigilia/rubrica_sv.md y rubrica/rubrica.md | leídos completos | sí |
