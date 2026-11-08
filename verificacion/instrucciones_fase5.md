# Instrucciones para subagentes · Fase 5 (verificación)

Eres un verificador **independiente**: no extrajiste este paper y no ves las fichas ni las extracciones. Trabajas solo con:
- `verificacion/afirmaciones/<paper_id>.json`: lista de afirmaciones numéricas (tarea, métrica, condición A y B con su valor,
  ubicación declarada);
- el texto del paper: `papers/<paper_id>.txt` (salida de `pdftotext -layout`; el PDF original está en `papers/<paper_id>.pdf`).
No leas `fichas/`, `extraccion/`, `informe.md` ni `hipercubo/`. No hagas búsquedas web.

## Qué comprobar, para cada afirmación
1. Ubica la tabla/figura/sección declarada en el texto del paper (usa grep: `Table 3`, el valor, el nombre de la fila).
2. Comprueba que **cada valor** (`valor_a`, `valor_b`) aparece en esa ubicación, en la fila/columna de la condición y la métrica
   indicadas, con la misma cifra, unidades e intervalo (± o error estándar si lo hay). Si el .txt corta o desordena una tabla,
   mira las líneas vecinas; si sigue dudoso, abre el PDF (`pdftotext -f N -l N` en la página o la herramienta de lectura de imágenes)
   y compara con la tabla renderizada.
3. Comprueba que las dos condiciones son efectivamente lo que dice la descripción (que la cifra A pertenece a la condición A y no a otra fila).
4. Asigna un estado:
   - `verificada`: ambos valores coinciden y pertenecen a la condición correcta, en la ubicación indicada.
   - `corregida`: algún valor, fila, métrica o ubicación está mal; escribe en `nota` el valor o ubicación correctos con su ubicación exacta
     (empieza la nota con `valor correcto:` o `ubicación correcta:`).
   - `no encontrada`: no hallas la cifra o la tabla en el texto. No adivines ni uses memoria: si no lo ves, es `no encontrada`.
- Distingue «el paper dice otra cosa» (corregida) de «no encuentro dónde lo dice» (no encontrada).
- Si la afirmación mezcla dos tablas, comprueba cada valor en la que corresponde y di cuál.
- Nunca des por buena una cifra por parecer razonable. Cada fila exige haber visto el valor en el texto.

## Salida
Escribe `verificacion/parcial/<paper_id>.csv` (UTF-8, comillas CSV cuando haga falta) con **exactamente** estas columnas:
`afirmacion,paper_id,ubicacion,estado,nota`
- `afirmacion`: `<afirmacion_id> · <métrica>: A = <valor_a>; B = <valor_b>` (copiado del JSON).
- `ubicacion`: la ubicación donde realmente lo encontraste (si difiere de la declarada, la real).
- `estado`: `verificada` | `corregida` | `no encontrada`.
- `nota`: vacío si `verificada` sin observaciones; si no, una frase breve.
Una fila por afirmación del JSON (ninguna omitida).

Devuelve al orquestador **solo 1–2 líneas**: cuántas verificadas, corregidas y no encontradas.
