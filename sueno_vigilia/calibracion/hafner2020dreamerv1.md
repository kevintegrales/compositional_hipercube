# Calibración SV · hafner2020dreamerv1 (Dreamer V1, arXiv:1912.01603v3, ICLR 2020)

Extracción: `sueno_vigilia/extraccion/hafner2020dreamerv1.json` (8 filas CMO, 3 condiciones Tarea A).

## Contraste con las codificaciones preliminares

- **Confirmo** D1 `anclado_real`: «Imagined trajectories start at the true model states st of observation sequences drawn from the agent's past experience» (Sec. 3, «Imagination environment»).
- **Confirmo** D2 `actuar` (modelos de acción y de valor, Sec. 2, Algorithm 1), D4 `no`, D5 `secuencia (H=15)` (Apéndice A, «Learning updates»; H = 10 en control discreto, Apéndice A «Discrete control»).
- **Confirmo con matiz** D3 `critico`: recompensas y valores predichos por modelos aprendidos (Algorithm 1; Ec. 4-6).
- **Corrijo** la fila «Dreamer (V1–V3)»: en V1 el latente es una gaussiana diagonal de 30 dimensiones (Apéndice A «Model components»), así que el estado es `000000` en la Tarea A, no el `111110` de V2. La fila agrupa tres versiones con locus distintos y no sirve para los bits.
- **Corrijo** el generador: el modelo del mundo cumple también el rol de «vigilia» (se entrena con experiencia real) y el aprendiz es otra cosa; ya lo dice la nota de la rúbrica, pero `fase = ambas` para el estado es lo único que lo expresa.
- D6 no tiene preliminar: «1 trayectoria de H=15 desde cada estado de un lote de 50×50; 100 pasos de actualización por episodio» (Algorithm 1; Apéndice A, «Learning updates», «Environment interaction»).

## Problemas de la rúbrica

1. **Falta una dimensión para «valor aprendido / bootstrapping»; D3 no la captura.** Sec. 3, Ec. 4-6: la variante sin valor usa `VR` (suma de recompensas hasta H); Dreamer usa `Vλ` con modelo de valor. Opciones: (a) D3 cambia de `critico` a otro valor; (b) D3 no cambia (ambos lo evalúa un modelo aprendido: el modelo de recompensa en un caso, recompensa más valor en el otro); (c) cambia solo la lista de aprendices en D2. Elegí (b)+(c): D3 sigue `critico` y D2 pasa de dos aprendices a uno. Pero entonces la comparación con/sin valor, que es lo central del paper, no cambia ningún valor de ninguna dimensión y no cae en ninguna arista. Propongo una dimensión o un valor nuevo («`critico_con_horizonte`» o «cola de valor»), o separar D3 en «qué modelo etiqueta» y «cuánto del futuro cubre la etiqueta».
2. **«Sin sueño» por otro algoritmo frente a ablación (PlaNet).** Sec. 6 «Baseline methods»: PlaNet «learns the same world model as Dreamer and selects actions via online planning without an action model». La rúbrica (B2 D0, B4) manda `entre_sistemas` si el control es otro algoritmo; pero aquí el modelo del mundo es el mismo y solo cambia qué se hace con lo imaginado (planificar al actuar frente a entrenar una política). Elegí `entre_sistemas`, `sugerido`, con confusores (CEM en línea, R=2 re-ejecutado, cómputo). Falta un criterio: «mismo componente generador, cambia solo el consumo» debería poder ser `ablacion_multiple`. Además PlaNet imagina en el momento de actuar; la rúbrica §0 lo declara «no es sueño», pero D0 = `no` con D1..D5 = `na` pierde que sí hay imaginación (con horizonte de planificación).
3. **H dentro de D5 no es una dimensión ordenada y se solapa con D6.** D5 solo tiene `un_paso`/`secuencia (H=…)`; cambiar H (Fig. 4, eje «Imagination Horizon») no cambia el valor `secuencia`, y también cambia cuántos pasos se sueñan por estado real (D6). Elegí registrar el contraste como `D5: secuencia (H=k1) → secuencia (H=k2)`, sin dosis aparte. Hay que decir si H es un valor de D5 (entonces es una dimensión ordinal) o una anotación (entonces los contrastes de horizonte no tienen dimensión). Hoy los barridos de H caen en el eje `horizonte` de Regla 0b del hipercubo de 6 bits, que es otra cosa.
4. **La Tarea B no admite comparaciones que cambian solo el objetivo de la vigilia.** Fig. 8 y Fig. 11 (reconstrucción vs contrastivo vs solo recompensa, «Reward prediction alone was not sufficient», Sec. 6): no cambia D0..D6. En la Tarea A tampoco hay bits: los tres son gaussianos continuos (`000000`; el InfoNCE es de ejemplos del lote, bit 3 = 0). No se registraron como CMO; son evidencia útil sobre la vigilia que la rúbrica no sabe guardar. Falta una dimensión «objetivo de la vigilia» o declarar que se excluyen.
5. **Contexto: valores sin criterio para `estocastico` y `horizonte`.** Sec. 6: tareas DMC con «randomized initial states» y los resultados de «sparse rewards»; Fig. 7: «tasks that require long-horizon credit assignment». El contexto es mixto dentro del mismo experimento (acrobot/hopper largo; walker reactivo). Elegí `horizonte = largo` en los CMO que citan Fig. 7 y `?` en `estocastico`, porque el paper no dice si la dinámica tiene azar relevante. La rúbrica no dice qué hacer cuando el contexto varía por tarea dentro de una fila CMO (¿una fila por tarea?).
6. **El eje de resultado de `eficiencia` frente a `rendimiento_final` no se distingue en comparaciones con presupuestos distintos.** Appendix G: Dreamer a 5×10^6 pasos vs D4PG/A3C a 10^8 pasos (823.39 vs 786.32 / 243.70). Elegí `eficiencia`. Pero el valor numérico es un rendimiento final a presupuestos desiguales; hace falta una regla («presupuesto desigual → `eficiencia`, anotar ambos presupuestos»).
7. **Registro de «afirmaciones agregadas».** Sec. 6, «Long horizons»: «Dreamer outperforms the alternatives on 16 of 20 tasks, with 4 ties» (Appendix D) mezcla dos controles (sin valor y PlaNet) y el paper dice «all 19 tasks» y «20 tasks» en la misma frase. La rúbrica no define cómo registrar un recuento agregado ni una inconsistencia del paper; lo copié tal cual con ambos controles en `b` y lo marqué en `confusores`.
8. **Locus de la acción discreta y de la política.** Apéndice A «Discrete control»: logits categóricos con gradientes straight-through. La política es un locus distinto del estado; la Regla 0 lo permite, pero el paper no lo compara, y la rúbrica no dice si una condición sin contraste debe registrarse. La dejé con `bits = ?` y explicación.

## Contrastes del paper útiles para la Tarea B

| id CMO | dimensión | tipo |
|---|---|---|
| hafner2020dreamerv1_m1 | D2 (con/sin valor; ver problema 1) | ablacion, sugerido, solo figura (Fig. 4) |
| hafner2020dreamerv1_m2 | D5 (H) | ablacion, sugerido, solo figura (Fig. 4) |
| hafner2020dreamerv1_m3 | D0 + D2 (PlaNet) | entre_sistemas, solo figura (Fig. 4) |
| hafner2020dreamerv1_m4 | D0 + D2 (recuento 16/20) | entre_sistemas, cifra (Sec. 6, Appendix D) |
| hafner2020dreamerv1_m5 | D2 (crédito largo) | ablacion, solo figura (Fig. 7, 10) |
| hafner2020dreamerv1_m6 | D0 (PlaNet, 823.39 vs 332.97) | entre_sistemas, cifra (Appendix G) |
| hafner2020dreamerv1_m7 | D0 (libres de modelo) | entre_sistemas, cifra (Appendix G) |
| hafner2020dreamerv1_m8 | D0 (cómputo 3 h vs 11 h) | entre_sistemas, cifra (Sec. 6) |

## Log

| 2026-11-22 | SV-0 | https://arxiv.org/pdf/1912.01603 | descargado a papers/hafner2020dreamerv1.pdf (v3), convertido con pdftotext | sí |
| 2026-11-22 | SV-0 | grep local del texto (ablat, horizon, PlaNet, Table, Figure, Appendix) | ubicados Fig. 4, 7, 8, 10, 11, Sec. 6, Apéndices A, D, G | sí |
