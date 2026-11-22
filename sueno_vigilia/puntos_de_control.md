# Puntos de control · Extensión sueño-vigilia

El usuario pidió avanzar sin detenerse («empieza con todo; solo detente cuando se agoten los créditos»).
Por eso los resúmenes de punto de control quedan aquí, en vez de esperar aprobación. Cada uno dice qué se
hizo, qué se decidió y qué conviene revisar.

---

## Fase 0 · Rúbrica (cerrada, aprobada por el usuario)

Rúbrica v2 en `rubrica_sv.md`, calibrada con 6 papers. El resumen está en la conversación y en la tabla
«Cambios frente a la v1». Durante la Fase 2 se agregó la v2.1: D0 por sueño y D2 con ruido.

---

## Fase 1 · Corpus (cerrada el 22-11-2026)

**Qué se hizo.** 8 subagentes Sonnet, uno por grupo de búsqueda, revisaron **180 filas**. Tras unir los
identificadores duplicados (el mismo arXiv con dos nombres; lista `ALIAS` en `corpus/unir.py`) quedaron
**168 candidatos distintos** en `corpus/corpus_sv.csv`.

| Resultado | Papers |
|---|---|
| Entran (`incluido = sí`) | 100 |
| Son SV pero sin comparación (`sin_comparacion`) | 14 |
| No entran | 46 |
| Sin texto accesible | 8 |

**Composición de los 100** (antes de la reevaluación del grupo 4). Por nivel: imaginación 33, frontera 31, replay generado 13, núcleo 12, replay real 8.
Por dominio: RL 47, neuro 12, lenguaje 12, continuo 10, composicional 7, percepción 7, mixto 2.
59 tienen comparaciones del sueño con cifras y 33 solo en figuras. Solo 7 aportan a la Tarea A (6 bits).

**Dimensiones más comparadas** (según el corpus; la Fase 2 lo precisa): D0 (hay sueño) 46, D1 (fuente) 35,
D8 (dosis y frecuencia) 30, D6 (horizonte o cierre) 19, fidelidad 15, D7 (curación) 13, D2 (ancla) 10. Casi
nada para D3 (función del aprendiz), D4 (señal) y D5 (reestructuración).

**Decisiones del orquestador.**
1. **Duplicados.** Diez papers aparecían con dos identificadores. Se unificaron con `ALIAS`, prefiriendo el
   id del corpus general cuando existía (p. ej. `hafner2025dreamerv3`).
2. **Conflictos entre grupos.** Prevalece la fila con más evidencia (`sí` > `sin_comparacion` > resto), como
   en el corpus general.
3. **Replay generativo sin la palabra «sueño».** El grupo 4 había excluido el replay generativo clásico (van
   de Ven 2018 y 2020, Atkinson, Ketz y otros) por no presentarse como sueño. La rúbrica lo incluye: el
   camino (a) de la sección 0 no exige el encuadre. Se le pidió al subagente reevaluarlas: pasan a `sv = sí`, nivel `replay_generado`, y entran cinco
   (atkinson2018pseudo, ketz2019world, vandeven2018rtf, vandeven2020bir, kim2025birstudy); Pomponi 2020 queda
   `sin_comparacion`.
4. **Frontera.** 31 papers son frontera. Sobre todo son LLMs cuyo «sueño» reorganiza memoria o contexto sin
   entrenar pesos (sleep-time compute, MemDream), y planificación con el modelo que entrena la política en
   estados reales (MuZero, EfficientZero, Hamrick et al.). Se conservan, marcados, para no perder diseños; el
   informe los reportará aparte.

**Para revisar.**
- Hay pocos papers composicionales con ablaciones del sueño (DreamCoder, ShapeCoder, PLAD, CodeIt). El
  dominio que más interesa al curso es el más pobre en evidencia.
- Los textos de Dyna (Sutton 1990), Hinton et al. 1995, Dayan et al. 1995, Mattar y Daw 2018 y Hopfield
  1983 no son accesibles desde el entorno.
- `serricchio2024daydream` es frontera porque su «sueño» no es una fase separada.

---

## Notas de la Fase 2 (en curso)

- `ellis2023codeit` (CodeIt, arXiv 2402.04858) tiene como primer autor a **Butt et al.**, no a Ellis. Se conserva
  el id para no romper referencias; el informe lo cita por sus autores reales.
- Casos frontera nuevos: `fachechi2019dream` (el «sueño» es una fórmula analítica sobre la matriz de pesos, sin
  datos soñados) y `guzel2025imagined` (sin vigilia que aprenda). El grafo y el mapa tendrán un filtro por nivel.
- **Armonizar en la Fase 3:** SRC en `bazhenov2026src` quedó como `?00010` y en `kubo2025eqprop` como `?00110`
  (difieren en el bit 4). Las espigas son un umbral determinista sobre entrada de Poisson; según la rúbrica el
  bit 4 debería ser 0 (no se conserva más de una alternativa). Revisar antes del cruce.

---

## Pausa a pedido del usuario (22-11-2026, ~19:40 UTC)

- **Fase 2 (cerrada después):** 86 de 101 papers con extracción validada (`sueno_vigilia/extraccion/`). Los 15 pendientes están
  en `sueno_vigilia/cola_fase2_pendiente.txt`; se lanzan con `sueno_vigilia/instrucciones_fase2.md`, uno por
  subagente Sonnet.
- **Cruce B preliminar** (`python3 sueno_vigilia/cruce/construir_b.py`; **sin verificar**, no citar todavía):
  1047 filas CMO (808 de sueño), 43 aristas observadas, 7 con al menos una ablación «establecida». Los
  `establecido` deben revisarse en la Fase 5: varios son «solo figura», y en `feinberg2018mve` la dirección de
  D0 parece invertida (hay que comprobar la orientación de a/b).
- **Pendiente antes del cruce final:** armonizar el bit 4 de SRC (ver arriba), D3 de dream2learn2026 →
  `anticipar` y D4 de WSCL y SESLR → `etiqueta_real`, decidir si los casos frontera entran al mapa (filtro
  por nivel en el grafo) y revisar las 265 filas `sin_dimension` como candidatas a dimensiones nuevas.

### Cambio de procedimiento (a pedido del usuario)
Los 15 papers restantes de la Fase 2 se extraen con **3 subagentes Sonnet de 5 papers cada uno** (agrupados por
tema) en vez de uno por paper, para no repetir 15 veces la lectura de rúbricas e instrucciones. Se aparta de
la regla «un subagente por unidad» de `CLAUDE.md` por decisión explícita del usuario (costo). Cada subagente
escribe un JSON por paper y no acumula contenido entre papers más allá de lo necesario.

## Fase 2 · Extracción (cerrada)
Los 100 papers incluidos tienen extracción validada (101 JSON: incluye la calibración). Los últimos 15 se
hicieron en 3 lotes de 5. Hallazgos que conviene recordar para la Fase 3:
- Muchos papers de RL offline (MOPO, COMBO, EfficientZero, MOReL) cambian **cómo se corrige o penaliza lo
  soñado**, algo que no cabe en D0–D8: candidato a dimensión nueva.
- `zhang2026dreamprover` tiene bit 6 = 1 (Lean verifica cada prueba de forma exacta), igual que DreamCoder y
  MWS: la identidad exacta aparece en el sueño-vigilia simbólico (H-A1), aunque sin contraste propio.
- `zahn2026dreaming` retracta su propio régimen histórico (Sec. 3.5); solo se registró el régimen emparejado.
