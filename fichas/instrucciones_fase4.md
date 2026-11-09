# Instrucciones para subagentes · Fase 4 (fichas por vértice)

Repositorio: `/home/user/compositional_hipercube`. Escribes **una** ficha: `fichas/<bits>.md`.
Lee primero `CLAUDE.md` y `rubrica/rubrica.md` (definición de los 6 bits, Regla 0 del *locus*, reglas del cruce).

## Qué puedes usar (y nada más)
- `python3 hipercubo/consultar_vertice.py <bits>`: resumen determinista de lo que `condiciones.csv` y `contrastes.csv`
  dicen de tu vértice (condiciones firmes y ambiguas, contrastes que lo tocan, vecinos). Empieza por aquí.
- `hipercubo/contrastes.csv`, `hipercubo/condiciones.csv`, `extraccion/<paper_id>.json` (para ver detalles, dudas y
  confusores de un paper concreto) y el capítulo en texto: `papers/capitulo.txt` (tabla de «firmas» en el cap. VI.1,
  Tabla 2; Tabla 1 en el cap. IV.7; Figura 20 en el cap. VI.1).
- **No hagas búsquedas nuevas** (ni web ni en los PDF de los papers). Si crees que falta un paper, va en «Pistas».

## Reglas
- Nunca inventes cifras ni referencias. Toda cifra lleva `paper_id` (identificador arXiv, que está en `extraccion/<id>.json`
  campo `enlace`) y ubicación exacta, copiadas de `contrastes.csv`/extracciones. Si una comparación es «solo figura», dilo
  y no pongas número.
- Etiquetas de certeza: **establecido** (experimento controlado, ablación limpia), **sugerido** (evidencia indirecta o con
  confusores o con «?» en los bits), **conjetura** (opinión nuestra). La sección «¿Vale la pena?» es siempre **conjetura**.
- «No se encontró evidencia» es una respuesta válida y esperada. No rellenes.
- Una condición con «?» en tu vértice es evidencia **ambigua**: se lista en aparte, nunca como «observada en este vértice».
- Sé conciso. La ficha completa no debería pasar de ~45 líneas.

## Plantilla (respeta los títulos exactos)
```markdown
# Vértice <bits>
Piezas activas: <lista, p. ej. 1 Capacidad, 3 Pérdida, 4 Modos>   (o «ninguna: continuo puro»)
Factibilidad: <factible | degenerado | no definido> (<dudoso: sí/no y por qué, una línea>)
Ejemplo de modelo en este vértice: <un ejemplo; si hay condición firme en este vértice, úsala con su paper_id; si no, la
construcción mínima de `vertices.csv` marcada como conjetura>

## ¿Se ha evaluado?
- Condiciones observadas en este vértice: <lista con paper_id, condición y ubicación; solo las SIN «?»>
- Condiciones ambiguas compatibles: <N condiciones; mencionar las 3–5 más relevantes con paper_id y qué bits son «?»>
- Contrastes que lo tocan: <los de distancia exacta 1 y las aristas hacia vecinos: bits que cambian, resultado, certeza>
- Si no hay nada: «No se encontró evidencia.»

## ¿Vale la pena? (conjetura)
<2 a 4 frases. Razonar desde la tabla de «firmas» del cap. VI.1 (Tabla 2 de `papers/capitulo.txt`): qué pieza activa aquí
debería ayudar y en qué tipo de problema, y qué pieza inactiva se pierde. Termina con la etiqueta «(conjetura)».>

## Qué cambió cada pieza
<Una línea por arista LIMPIA que sale de este vértice (campo `aristas_limpias`): qué cambió al activar o desactivar esa
pieza, con cifra y fuente (paper_id, ubicación) y certeza. Si no hay aristas limpias: «No hay aristas limpias desde este
vértice.» y, solo si ayuda, una línea con la arista «casi limpia» más informativa (distancia 1 pero certeza «sugerido»),
marcada como sugerido.>

## Pistas
<Papers o experimentos que faltaría mirar; vacío si no hay.>
```

## Salida
Devuelve al orquestador **solo 1–2 líneas** (si hay evidencia firme o no, y cuántas aristas limpias). Nada más.
