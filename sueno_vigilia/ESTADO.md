# Estado de la extensión «Sueño-Vigilia» · guía de traspaso

Última actualización: 09-12-2026 (rama `main`). **Cierre:** la Tarea A está terminada y es la sección 3.3 del informe
final; la Tarea B queda como **propuesta de experimento** en [`PROPUESTA_TAREA_B.md`](PROPUESTA_TAREA_B.md), y sus
cifras son las de un piloto. Este archivo basta para que otra
persona u otro modelo continúe el trabajo sin el historial de la conversación. Léelo junto con `CLAUDE.md`
(reglas no negociables del proyecto), `sueno_vigilia/plan.md` (plan y decisiones) y
`sueno_vigilia/puntos_de_control.md` (resumen y decisiones de cada fase).

## Qué se busca

- **Tarea A:** ¿se aplica el paquete de 6 piezas de discretización (`rubrica/rubrica.md`) a los algoritmos de
  sueño-vigilia?
- **Tarea B:** descomponer el sueño-vigilia en sus propias dimensiones (roles fijos + D0–D8; `rubrica_sv.md`),
  mapear qué se ha probado (contexto–mecanismo–resultado) y proponer cuándo conviene soñar. Cubre RL y
  aprendizaje composicional.

## Estado por fase

| Fase | Estado | Dónde está |
|---|---|---|
| 0 · Rúbrica | cerrada (v2.1) | `rubrica_sv.md`, `calibracion/` |
| 1 · Corpus | cerrada: 168 candidatos, 100 incluidos | `corpus/corpus_sv.csv` (se regenera con `corpus/unir.py` desde `corpus/parcial/`) |
| 2 · Extracción | cerrada: 101 JSON validados | `extraccion/<paper_id>.json`; validar con `validar.py` |
| 3 · Cruce y grafos | cerrada | `cruce/` (B) y `cruce/hipercubo_union/` (A); grafos `cruce/grafo.html` y `../hipercubo/grafo.html` |
| 5 · Verificación | cerrada | `verificacion/` (`auto.csv`, `verificacion_sv.csv`) |
| 4 · Fichas | cerrada (script) | `fichas/` (`generar_fichas.py`) |
| 6 · Informe | Tarea A: cerrada (informe final, sección 3.3). Tarea B: propuesta, no se redactó | `PROPUESTA_TAREA_B.md` |

## Cómo reconstruir todo (determinista, sin LLM)

```bash
python3 sueno_vigilia/bajar_textos.py                       # textos a papers/ (no van en git; ~350 archivos)
python3 sueno_vigilia/corpus/unir.py                        # corpus_sv.csv
python3 sueno_vigilia/validar.py sueno_vigilia/extraccion/*.json
python3 sueno_vigilia/cruce/construir_b.py                  # Tarea B: cmo.csv, aristas_b.csv, mapas, series
python3 sueno_vigilia/cruce/grafo_web.py                    # grafo de la Tarea B
python3 hipercubo/construir.py --entradas extraccion sueno_vigilia/extraccion --salida sueno_vigilia/cruce/hipercubo_union
python3 hipercubo/grafo_web.py --entradas extraccion sueno_vigilia/extraccion \
    --hipercubo sueno_vigilia/cruce/hipercubo_union --sv-csv sueno_vigilia/corpus/corpus_sv.csv   # grafo de la Tarea A
python3 sueno_vigilia/verificacion/verificar_auto.py        # verificación de cifras contra papers/*.txt
```
`construir.py` requiere `matplotlib`. Sin argumentos, `hipercubo/construir.py` reproduce el hipercubo general
original. El grafo de la Tarea A en `hipercubo/grafo.html` es la versión unida (corpus general + SV).

## Resultados principales (verificados en la Fase 5; resumen en `puntos_de_control.md`)

- **Tarea B (piloto, preliminar):** 1167 filas CMO (900 del sueño); 78 arcos posibles, 23 con comparaciones y 7 revisados (con al
  menos una ablación limpia).
  - D0 «hay sueño»: 341 comparaciones, 26 limpias; gana con sueño en 272, sin sueño en 28 y empatan o son
    mixtas 41. Casi nunca se igualan las actualizaciones.
  - D1 generada frente a real guardada: 14 a favor de generada y 18 de real (7 limpias); apunta a la fidelidad
    como variable central.
  - D7 filtrar los sueños frente a no filtrar: 26 frente a 3 (2 limpias).
  - D3 (función del aprendiz) no tiene ninguna comparación.
  - 290 filas sin dimensión (282 en el recuento de la Fase 3). Grupos candidatos a dimensiones nuevas (**conjetura**): arquitectura del
    generador, qué se elige soñar, estimador del valor, corrección o penalización de lo soñado, regla
    sináptica, espacio del replay y tipo de etiqueta.
- **Tarea A:** con el corpus general ampliado a 79 papers, la unión tiene 172 papers (93 de SV que no estaban en el
  general); vértices firmes de 14 a 17, aristas limpias siguen en 5. El SV agrega
  los vértices `000011` y `001111` (identidad exacta; firmes por DreamCoder, CodeIt y ShapeCoder; MWS solo vía «?»). MWS frente a RWS es
  la primera comparación que puede caer en una arista de la pieza 6: es dudosa y `sugerido` (apoya H-A1 sin
  establecerla).

## Qué faltaba al 22-11-2026 (histórico)

La Fase 4 se cerró después con `fichas/generar_fichas.py`. La Fase 6 se resolvió así: la Tarea A entró al informe
final y la Tarea B quedó como propuesta (`PROPUESTA_TAREA_B.md`).

**Fase 4 · Fichas** (`sueno_vigilia/fichas/`). Se pueden escribir **sin subagentes** a partir de los CSV de
`cruce/`:
- una ficha por dimensión (D0–D8 y fidelidad): qué valores existen, qué arcos tienen evidencia, la dirección,
  las ablaciones limpias (cifra y ubicación tomadas de `cmo.csv`) y los `mecanismo_declarado`;
- una ficha por rasgo de contexto (`mapa_contexto.csv`), sobre si el efecto cambia por dominio, presupuesto,
  no estacionariedad, etc.;
- una ficha de candidatos a dimensión nueva (`sin_dimension.csv`).
Toda cifra citada debe salir de `cmo.csv` con su ubicación. Las filas `solo_figura` se citan sin cifra.

**Fase 6 · Informe** (`sueno_vigilia/informe.md` y `sueno_vigilia/resumen.md`, en palabras sencillas, como
el `informe.md` y el `resumen.md` de la raíz):
1. Tarea A: el resultado y H-A1, H-A2, H-A3 (ver `plan.md`).
2. Tarea B: el mapa de brechas, lo que se sostiene y lo que no, y la brecha de D3.
3. **Cuándo conviene soñar**: proposiciones contexto–mecanismo–resultado con etiqueta. `establecido` solo si
   la respalda un arco revisado; si no, `sugerido` o `conjetura`.
4. Límites: cifras verificadas, pero criterio verificado solo en las filas `establecido`; casos frontera (31);
   papers sin texto (Dyna, Hinton 1995, Mattar y Daw); datos de 2026 sin contraste externo.

## Reglas de trabajo vigentes (decididas con el usuario)

- Subagentes: modelo Sonnet y **los menos posibles** (el usuario lo pidió por costo); agrupar varias unidades
  por subagente. Lo determinista se hace con scripts.
- Commit y push frecuentes, para no perder trabajo si se agota el uso.
- Puntos de control: el usuario aprobó avanzar sin detenerse; los resúmenes van en `puntos_de_control.md`.
- Nunca inventar cifras ni referencias. «No encontrado» es válido. Toda recomendación es `conjetura` salvo
  evidencia.
