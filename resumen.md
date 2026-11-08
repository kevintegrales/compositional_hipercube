# Resumen (versión preliminar)

## 1. Resultados
Discretizar un modelo cambia seis cosas a la vez: cuánta información cabe, cómo se entrega el código, qué pérdida se usa, si se elige entre futuros distintos, si se redondea y si se pueden comparar estados por igualdad exacta. Cada combinación de esas seis es un «vértice» de un cubo de 64.

Revisamos 106 papers y 59 tenían comparaciones útiles. **Solo 14 vértices de 64 tienen evidencia firme**, 34 solo ambigua y 16 ninguna. De las 192 comparaciones posibles entre vértices vecinos, **solo 5 están bien aisladas** (**establecido**).

- **Mejor estudiada:** la pérdida. Clasificar en vez de regresar suele ayudar en aprendizaje por refuerzo en línea (por ejemplo, 54,2 frente a 49,6 en TD-MPC2), pero en offline el resultado es mixto y en un caso de química regresionar gana (**establecido**, con matices).
- **Poco estudiadas:** capacidad, geometría, modos y redondeo tienen una sola comparación limpia cada una. La **identidad exacta no tiene ninguna**.
- **Contrastes más reveladores:**
  - Con varios predictores en vez de uno, el error baja de 2,8426 a 2,0766 (MoP-JEPA, **establecido**).
  - Redondear un mismo modelo con la capacidad controlada casi no cambia el resultado (32,75 frente a 32,47 dB, **establecido** pero pequeño y mixto).
  - One-hot frente a vectores solo importa en una tarea de control (**establecido**, solo en una figura).
- **Combinaciones sin evidencia que parecen prometedoras** (**conjetura**): varios futuros posibles sobre un estado continuo con ruido calibrado, y comparar por igualdad una clave auxiliar sin discretizar el estado.
- **Frente al capítulo:** se confirma que la pieza 6 no tiene experimento que la aísle. Se matiza que Meyer et al. no aísla la geometría, que Garrido et al. aísla más el redondeo que la capacidad, y que la cifra «0,85 frente a 0,02–0,09» de MoP-JEPA no aparece en el texto de arXiv leído. También apareció un caso donde clasificar pierde (**sugerido**).

## 2. Metodología explicada con sencillez
**Por qué papers y no vértices.** Un vértice solo no tiene «efecto»: el efecto aparece al comparar dos. Buscar «¿alguien probó 101100?» 64 veces habría encontrado los mismos papers una y otra vez. Primero leímos los papers y anotamos, de cada comparación, qué piezas cambiaban. Luego un programa, sin modelos de lenguaje, cruzó todo con el cubo.

**Vértice, contraste y ablación limpia.** Un vértice es una de las 64 combinaciones. Un contraste es la comparación entre dos. Es una ablación limpia si cambia exactamente una pieza y no hay otras diferencias importantes (tamaño, hiperparámetros, arquitectura). Si el paper no permite decidir una pieza, queda un «?» y la comparación no cuenta como limpia, aunque podría serlo.

**Qué papers entraron.** Entraron los que traen al menos una comparación numérica entre dos condiciones que difieren en alguna pieza, sobre lo mismo. Salieron los que solo se comparan con otras arquitecturas.

**Cómo evitamos inventar.** Cada cifra lleva su paper y su tabla. Otros lectores, que no habían visto las fichas, comprobaron 191 comparaciones contra el texto original: 190 coincidieron y una tenía mal la tabla. Los resultados solo visibles en figuras se anotaron sin cifra.

**Límites.** Hay muchos «?». Casi todo es evidencia «sugerida» y no «establecida». Algunos papers son de 2026 y no se contrastaron con otras fuentes. Las cifras del capítulo no se verificaron. Stochastic MuZero no se pudo leer. Faltó revisar las figuras a ojo en un par de casos.

**Preguntas abiertas**
- ¿Qué pasa con la identidad exacta cuando se aísla de las otras cinco piezas?
- ¿La ventaja del redondeo crece con el horizonte en rollouts, y no solo en reconstrucción?
- ¿Se mantiene el efecto de la pérdida en tareas continuas fuera del aprendizaje por refuerzo?
- ¿Cuántos de los vértices con «?» quedarían limpios si se leyeran con más detalle los apéndices?
