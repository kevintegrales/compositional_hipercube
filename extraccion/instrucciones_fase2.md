# Instrucciones para subagentes · Fase 2 (extracción)

Repositorio: `/home/user/compositional_hipercube`. Lee primero `CLAUDE.md` y **`rubrica/rubrica.md` completa**
(definición de los 6 bits, Regla 0 del *locus*, Regla 0b de los *ejes*, casos dudosos y codificaciones preliminares).
La rúbrica manda sobre tu intuición y sobre las codificaciones preliminares.

## Qué hacer
1. Lee el paper en `papers/<paper_id>.txt` (texto de `papers/<paper_id>.pdf`). No solo el resumen:
   las ablaciones suelen estar en el apéndice. Usa grep para ubicar tablas/figuras (`Table`, `Figure`, `ablat`,
   `discrete`, `continuous`, `one-hot`, `quantiz`, `cross-entropy`, `MSE`, `regression`, `categorical`, …)
   y lee las secciones relevantes. Si el .txt corta una tabla, revisa las líneas vecinas.
2. Identifica las **condiciones** (variantes del modelo) que intervienen en comparaciones relevantes para la
   rúbrica y codifícalas con 6 bits. Usa `?` si el paper no permite decidir y explica la duda en `dudas`
   (clave = número de bit, `"1"`..`"6"`). Para un bit que no aplica, pon `0` y en `dudas` el valor `"na: <razón>"`.
3. Registra las **comparaciones**: pares de condiciones sobre el mismo locus, con su cifra y ubicación exacta.

## Formato (único para todos los papers)
`extraccion/<paper_id>.json`:
```json
{
  "paper_id": "meyer2024",
  "titulo": "...",
  "enlace": "https://arxiv.org/abs/2312.01203",
  "version_leida": "v3 (si se ve en el PDF; si no, \"desconocida\")",
  "condiciones": [
    {"id": "meyer2024_onehot", "descripcion": "VQ-VAE, códigos entregados como multi-one-hot",
     "locus": "estado", "bits": "111?10",
     "dudas": {"4": "el prior es categórico pero no se ve si se muestrea al hacer rollouts"}}
  ],
  "comparaciones": [
    {"id": "meyer2024_c1", "eje": "piezas",
     "a": "meyer2024_onehot", "b": "meyer2024_cuantizado",
     "contexto_a": "", "contexto_b": "",
     "tarea": "Minigrid door-key, rollouts de 30 pasos", "dominio": "RL basado en modelo",
     "metrica": "KL entre distribuciones de estados (menos es mejor)",
     "valor_a": "…", "valor_b": "…",
     "resultado": "a mejor que b",
     "magnitud": "…",
     "ubicacion": "Figura 4, sección 3.2.3",
     "solo_figura": false,
     "confusores": ["pérdida: MSE en b, CE en a"],
     "certeza": "establecido",
     "nota": ""}
  ],
  "notas_generales": ""
}
```

### Reglas de los campos
- `id` de condición: `<paper_id>_<nombre_corto>`; de comparación: `<paper_id>_c<n>`.
- `locus`: `estado`, `azar`, `accion`, `objetivo`, `tokens_entrada`, `tokens_imagen`, `tokens_audio`, `programa`,
  `representacion` (SSL), u otro nombre explícito. Solo compara condiciones con el mismo locus.
- `eje`: `piezas` (cambia al menos un bit, o pretende hacerlo), `entorno`, `horizonte`, `estimador`, `tamaño`.
  En los ejes distintos de `piezas`, `a` y `b` pueden ser la misma condición; usa `contexto_a`/`contexto_b`
  para decir qué cambia (p. ej. «Go» / «2048»).
- `valor_a`, `valor_b`: **copiados tal cual** del paper, con unidades, ± o intervalos. Si la comparación solo
  está en una figura sin cifras, pon `"solo figura"` en ambos, `solo_figura: true`, y en `resultado` la
  dirección que el texto o la figura muestran sin ambigüedad. **Nunca** leas cifras a ojo de un gráfico.
- `resultado`: `a mejor que b`, `b mejor que a`, `a ≈ b` (el paper lo dice o la diferencia está dentro del
  error reportado), o `mixto` (explica en `nota`). «Mejor» según la dirección de la métrica.
- `magnitud`: diferencia absoluta o relativa calculada solo con las cifras copiadas (o vacía).
- `confusores`: todo lo que cambia además de las piezas: tamaño, estimador del gradiente, hiperparámetros,
  arquitectura acompañante, tokenizador distinto, número de pasos de entrenamiento, etc. (cap. VI de `docs/main.pdf`).
- `certeza`: `establecido` si la comparación es controlada (solo cambian las piezas codificadas y no hay
  confusores relevantes); `sugerido` si hay confusores o es evidencia indirecta.
- Muchas filas: si una tabla tiene muchas tareas, registra la fila agregada (media, mediana, IQM) si existe;
  si no, hasta 4 tareas representativas y dilo en `nota`. Máximo ~15 comparaciones por paper; prioriza
  las que aíslan menos bits.
- Si el paper no tiene ninguna comparación que cumpla, escribe igual el JSON con `comparaciones: []` y explica
  en `notas_generales` por qué (el corpus lo dio por incluido; tu lectura manda).

## Validación y salida
- Ejecuta `python3 extraccion/validar.py extraccion/<paper_id>.json` y corrige hasta que diga OK.
- No modifiques otros archivos. No hagas búsquedas web: trabaja solo con el texto del paper y la rúbrica.
- Devuelve al orquestador **solo 1–2 líneas**: número de condiciones y comparaciones, y la duda más importante.
