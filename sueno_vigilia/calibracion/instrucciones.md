# Instrucciones · Calibración de la rúbrica SV (Fase 0)

Repositorio: `/home/user/compositional_hipercube`. Lee primero `CLAUDE.md`, `sueno_vigilia/rubrica_sv.md`
(completa) y `rubrica/rubrica.md` (los 6 bits, la Regla 0 del locus y la Regla 0b de los ejes).

Objetivo: probar si la rúbrica SV permite codificar un paper sin ambigüedad. **Lo más valioso de tu trabajo es
detectar dónde la rúbrica no alcanza**, no forzar una codificación.

## Pasos
1. Baja el PDF a `papers/<paper_id>.pdf` (`mkdir -p papers && curl -sSL -o papers/<id>.pdf https://arxiv.org/pdf/<arxiv_id>`)
   y conviértelo con `pdftotext -layout`. Si ya existe, no lo bajes de nuevo. No eludas bloqueos.
2. Usa grep para ubicar el algoritmo, las ablaciones y el apéndice (`ablat`, `without`, `dream`, `sleep`,
   `fantas`, `imagin`, `replay`, `Table`, `Figure`, `horizon`, `ratio`). Lee las secciones relevantes.
3. Escribe `sueno_vigilia/extraccion/<paper_id>.json` con el formato de la sección «Formato de salida» de la
   rúbrica (Tarea A y Tarea B). Cifras copiadas tal cual, con ubicación exacta. Nunca leas valores a ojo de un
   gráfico. «No encontrado» es válido.
4. Escribe `sueno_vigilia/calibracion/<paper_id>.md` con:
   - **Contraste con las codificaciones preliminares** de la rúbrica: qué confirmas y qué corriges, con ubicación.
   - **Problemas de la rúbrica**: cada caso donde dudaste entre dos valores, donde un valor faltaba o donde una
     definición se podía leer de dos maneras. Para cada uno: la cita o sección del paper, las opciones y la que
     elegiste (y por qué). Máximo 8, los más importantes primero.
   - **Contrastes del paper útiles para la Tarea B**: lista breve (id CMO, dimensión, tipo).
5. Al final de tu `.md`, una sección `## Log` con una fila por búsqueda o descarga, en el formato
   `| 2026-11-22 | SV-0 | <fuente> | <resultado breve> | sí/no |` (el orquestador la copia a `logs/busquedas.md`;
   no edites ese archivo, porque otros subagentes trabajan en paralelo).

No modifiques otros archivos. No hagas búsquedas web, salvo para confirmar un identificador.
Devuelve al orquestador **solo 1–2 líneas**: número de filas CMO y el problema más importante de la rúbrica.
