# Contexto · ¿cambia el efecto según la situación?

Cada tabla cruza los arcos con un rasgo del problema (`mapa_contexto.csv`). Celda = comparaciones (a favor del 1.º valor : a favor del 2.º). «?» = el paper no declara el rasgo. Generado por script.

## dominio

| Arco | ? | composicional | continuo | lenguaje | percepcion | rl |
|---|---|---|---|---|---|---|
| `D0: ? — no` | · | · | · | · | 3 (0:0) | · |
| `D0: ? — sí` | · | · | · | 1 (0:1) | · | 2 (0:2) |
| `D0: no — sí` | 19 (2:15) | 14 (3:11) | 31 (4:24) | 59 (4:51) | 116 (5:101) | 102 (10:70) |
| `D1: ? — generada` | · | · | · | · | · | 1 (1:0) |
| `D1: ? — mezcla` | · | · | · | · | · | 1 (0:1) |
| `D1: generada — mezcla` | · | 3 (0:3) | · | · | 2 (0:1) | 3 (0:0) |
| `D1: generada — real_guardada` | · | 6 (2:4) | · | 10 (4:5) | 10 (3:3) | 16 (5:6) |
| `D1: generada — ruido` | · | · | · | · | 2 (2:0) | · |
| `D1: mezcla — real_guardada` | · | 3 (3:0) | · | 1 (1:0) | 2 (1:0) | 5 (1:0) |
| `D1: na — ruido` | · | · | · | · | 2 (0:0) | · |
| `D2: ? — anclado_real` | · | · | · | · | · | 1 (0:1) |
| `D2: ? — mezcla` | · | 3 (3:0) | · | · | · | · |
| `D2: anclado_real — condicionado` | · | · | · | 1 (0:0) | · | · |
| `D2: anclado_real — libre` | · | 3 (2:1) | · | · | · | 3 (2:1) |
| `D2: anclado_real — mezcla` | · | · | · | · | 4 (3:0) | · |
| `D2: anclado_real — na` | · | 3 (1:2) | · | · | · | 1 (1:0) |
| `D2: condicionado — libre` | · | · | · | 6 (5:0) | 2 (2:0) | · |
| `D2: condicionado — mezcla` | · | · | · | · | 2 (0:1) | · |
| `D2: condicionado — na` | · | · | · | · | 2 (1:1) | 1 (1:0) |
| `D2: libre — mezcla` | · | · | · | · | 1 (0:0) | · |
| `D2: libre — na` | · | 3 (1:2) | · | · | · | 5 (1:0) |
| `D2: mezcla — na` | · | · | · | · | 2 (1:0) | · |
| `D4: ? — busqueda_verificada` | · | 2 (2:0) | · | · | · | · |
| `D4: ? — causa_conocida` | · | 3 (3:0) | · | · | 2 (1:0) | · |
| `D4: ? — etiqueta_real` | · | · | · | · | 2 (1:0) | · |
| `D4: ? — maestro` | · | 3 (3:0) | · | · | 5 (0:3) | · |
| `D4: autosupervisada — causa_conocida` | · | · | · | · | 1 (1:0) | · |
| `D4: causa_conocida — etiqueta_real` | · | · | · | · | 2 (1:1) | · |
| `D4: causa_conocida — maestro` | · | 6 (2:4) | · | · | · | · |
| `D4: critico — etiqueta_real` | · | · | · | · | · | 1 (1:0) |
| `D4: critico — na` | · | · | · | · | · | 1 (1:0) |
| `D4: critico — recompensa_tarea` | · | · | · | · | · | 1 (1:0) |
| `D4: etiqueta_real — maestro` | · | · | · | 1 (0:1) | · | · |
| `D4: na — recompensa_tarea` | · | · | · | 3 (0:3) | · | · |
| `D5: ? — expande` | · | · | · | 1 (0:1) | · | · |
| `D5: expande — no` | · | · | 2 (0:2) | 3 (3:0) | · | · |
| `D5: no — poda` | · | · | · | 2 (0:1) | · | · |
| `D5: no — refactoriza` | · | 4 (0:4) | · | · | · | · |
| `D6.cierre: truncado — valor_aprendido` | · | · | · | · | · | 4 (2:2) |
| `D6.longitud: ? — secuencia` | · | · | · | · | · | 1 (0:1) |
| `D6.longitud: secuencia — un_paso` | · | · | · | · | · | 16 (15:1) |
| `D7: ? — ninguna` | · | · | · | · | · | 1 (1:0) |
| `D7: filtro — ninguna` | · | 2 (0:2) | · | 8 (5:0) | 2 (2:0) | 21 (19:1) |

## presupuesto

| Arco | ? | amplio | restringido |
|---|---|---|---|
| `D0: ? — no` | 3 (0:0) | · | · |
| `D0: ? — sí` | 1 (0:1) | 2 (0:2) | · |
| `D0: no — sí` | 289 (25:228) | 6 (1:2) | 46 (2:42) |
| `D1: ? — generada` | 1 (1:0) | · | · |
| `D1: ? — mezcla` | 1 (0:1) | · | · |
| `D1: generada — mezcla` | 6 (0:4) | 2 (0:0) | · |
| `D1: generada — real_guardada` | 41 (13:18) | · | 1 (1:0) |
| `D1: generada — ruido` | 2 (2:0) | · | · |
| `D1: mezcla — real_guardada` | 8 (5:0) | · | 3 (1:0) |
| `D1: na — ruido` | 2 (0:0) | · | · |
| `D2: ? — anclado_real` | · | · | 1 (0:1) |
| `D2: ? — mezcla` | 3 (3:0) | · | · |
| `D2: anclado_real — condicionado` | 1 (0:0) | · | · |
| `D2: anclado_real — libre` | 5 (4:1) | · | 1 (0:1) |
| `D2: anclado_real — mezcla` | 4 (3:0) | · | · |
| `D2: anclado_real — na` | 4 (2:2) | · | · |
| `D2: condicionado — libre` | 8 (7:0) | · | · |
| `D2: condicionado — mezcla` | 2 (0:1) | · | · |
| `D2: condicionado — na` | 2 (1:1) | · | 1 (1:0) |
| `D2: libre — mezcla` | 1 (0:0) | · | · |
| `D2: libre — na` | 5 (1:2) | · | 3 (1:0) |
| `D2: mezcla — na` | 2 (1:0) | · | · |
| `D4: ? — busqueda_verificada` | 2 (2:0) | · | · |
| `D4: ? — causa_conocida` | 5 (4:0) | · | · |
| `D4: ? — etiqueta_real` | 2 (1:0) | · | · |
| `D4: ? — maestro` | 8 (3:3) | · | · |
| `D4: autosupervisada — causa_conocida` | 1 (1:0) | · | · |
| `D4: causa_conocida — etiqueta_real` | 2 (1:1) | · | · |
| `D4: causa_conocida — maestro` | 6 (2:4) | · | · |
| `D4: critico — etiqueta_real` | · | · | 1 (1:0) |
| `D4: critico — na` | 1 (1:0) | · | · |
| `D4: critico — recompensa_tarea` | 1 (1:0) | · | · |
| `D4: etiqueta_real — maestro` | 1 (0:1) | · | · |
| `D4: na — recompensa_tarea` | 3 (0:3) | · | · |
| `D5: ? — expande` | 1 (0:1) | · | · |
| `D5: expande — no` | 5 (3:2) | · | · |
| `D5: no — poda` | 2 (0:1) | · | · |
| `D5: no — refactoriza` | 2 (0:2) | · | 2 (0:2) |
| `D6.cierre: truncado — valor_aprendido` | 4 (2:2) | · | · |
| `D6.longitud: ? — secuencia` | · | · | 1 (0:1) |
| `D6.longitud: secuencia — un_paso` | 14 (13:1) | 2 (2:0) | · |
| `D7: ? — ninguna` | 1 (1:0) | · | · |
| `D7: filtro — ninguna` | 20 (14:3) | · | 13 (12:0) |

## no_estacionario

| Arco | ? | no | sí |
|---|---|---|---|
| `D0: ? — no` | 3 (0:0) | · | · |
| `D0: ? — sí` | 1 (0:1) | 2 (0:2) | · |
| `D0: no — sí` | 60 (5:49) | 133 (15:103) | 148 (8:120) |
| `D1: ? — generada` | 1 (1:0) | · | · |
| `D1: ? — mezcla` | 1 (0:1) | · | · |
| `D1: generada — mezcla` | · | 7 (0:4) | 1 (0:0) |
| `D1: generada — real_guardada` | · | 9 (3:6) | 33 (11:12) |
| `D1: generada — ruido` | · | · | 2 (2:0) |
| `D1: mezcla — real_guardada` | · | 4 (3:0) | 7 (3:0) |
| `D1: na — ruido` | · | · | 2 (0:0) |
| `D2: ? — anclado_real` | · | 1 (0:1) | · |
| `D2: ? — mezcla` | · | 3 (3:0) | · |
| `D2: anclado_real — condicionado` | · | · | 1 (0:0) |
| `D2: anclado_real — libre` | · | 6 (4:2) | · |
| `D2: anclado_real — mezcla` | · | 4 (3:0) | · |
| `D2: anclado_real — na` | · | 3 (1:2) | 1 (1:0) |
| `D2: condicionado — libre` | · | · | 8 (7:0) |
| `D2: condicionado — mezcla` | · | 1 (0:1) | 1 (0:0) |
| `D2: condicionado — na` | · | 1 (0:1) | 2 (2:0) |
| `D2: libre — mezcla` | · | 1 (0:0) | · |
| `D2: libre — na` | · | 4 (2:2) | 4 (0:0) |
| `D2: mezcla — na` | · | 1 (0:0) | 1 (1:0) |
| `D4: ? — busqueda_verificada` | · | 2 (2:0) | · |
| `D4: ? — causa_conocida` | · | 4 (4:0) | 1 (0:0) |
| `D4: ? — etiqueta_real` | · | 1 (0:0) | 1 (1:0) |
| `D4: ? — maestro` | · | 3 (3:0) | 5 (0:3) |
| `D4: autosupervisada — causa_conocida` | · | 1 (1:0) | · |
| `D4: causa_conocida — etiqueta_real` | · | 1 (0:1) | 1 (1:0) |
| `D4: causa_conocida — maestro` | · | 6 (2:4) | · |
| `D4: critico — etiqueta_real` | · | 1 (1:0) | · |
| `D4: critico — na` | · | 1 (1:0) | · |
| `D4: critico — recompensa_tarea` | · | · | 1 (1:0) |
| `D4: etiqueta_real — maestro` | · | · | 1 (0:1) |
| `D4: na — recompensa_tarea` | · | · | 3 (0:3) |
| `D5: ? — expande` | 1 (0:1) | · | · |
| `D5: expande — no` | 2 (2:0) | · | 3 (1:2) |
| `D5: no — poda` | 2 (0:1) | · | · |
| `D5: no — refactoriza` | · | 4 (0:4) | · |
| `D6.cierre: truncado — valor_aprendido` | · | 4 (2:2) | · |
| `D6.longitud: ? — secuencia` | · | 1 (0:1) | · |
| `D6.longitud: secuencia — un_paso` | 9 (9:0) | 6 (5:1) | 1 (1:0) |
| `D7: ? — ninguna` | · | 1 (1:0) | · |
| `D7: filtro — ninguna` | 2 (2:0) | 21 (17:3) | 10 (7:0) |

## estocastico

| Arco | ? | mixto | no | sí |
|---|---|---|---|---|
| `D0: ? — no` | 3 (0:0) | · | · | · |
| `D0: ? — sí` | 1 (0:1) | 2 (0:2) | · | · |
| `D0: no — sí` | 299 (24:240) | 2 (0:2) | 36 (3:27) | 4 (1:3) |
| `D1: ? — generada` | 1 (1:0) | · | · | · |
| `D1: ? — mezcla` | 1 (0:1) | · | · | · |
| `D1: generada — mezcla` | 8 (0:4) | · | · | · |
| `D1: generada — real_guardada` | 42 (14:18) | · | · | · |
| `D1: generada — ruido` | 2 (2:0) | · | · | · |
| `D1: mezcla — real_guardada` | 11 (6:0) | · | · | · |
| `D1: na — ruido` | 2 (0:0) | · | · | · |
| `D2: ? — anclado_real` | 1 (0:1) | · | · | · |
| `D2: ? — mezcla` | 3 (3:0) | · | · | · |
| `D2: anclado_real — condicionado` | 1 (0:0) | · | · | · |
| `D2: anclado_real — libre` | 4 (2:2) | · | · | 2 (2:0) |
| `D2: anclado_real — mezcla` | 4 (3:0) | · | · | · |
| `D2: anclado_real — na` | 4 (2:2) | · | · | · |
| `D2: condicionado — libre` | 8 (7:0) | · | · | · |
| `D2: condicionado — mezcla` | 2 (0:1) | · | · | · |
| `D2: condicionado — na` | 3 (2:1) | · | · | · |
| `D2: libre — mezcla` | 1 (0:0) | · | · | · |
| `D2: libre — na` | 8 (2:2) | · | · | · |
| `D2: mezcla — na` | 2 (1:0) | · | · | · |
| `D4: ? — busqueda_verificada` | · | · | 2 (2:0) | · |
| `D4: ? — causa_conocida` | 5 (4:0) | · | · | · |
| `D4: ? — etiqueta_real` | 2 (1:0) | · | · | · |
| `D4: ? — maestro` | 8 (3:3) | · | · | · |
| `D4: autosupervisada — causa_conocida` | 1 (1:0) | · | · | · |
| `D4: causa_conocida — etiqueta_real` | 2 (1:1) | · | · | · |
| `D4: causa_conocida — maestro` | 6 (2:4) | · | · | · |
| `D4: critico — etiqueta_real` | 1 (1:0) | · | · | · |
| `D4: critico — na` | 1 (1:0) | · | · | · |
| `D4: critico — recompensa_tarea` | 1 (1:0) | · | · | · |
| `D4: etiqueta_real — maestro` | 1 (0:1) | · | · | · |
| `D4: na — recompensa_tarea` | 3 (0:3) | · | · | · |
| `D5: ? — expande` | 1 (0:1) | · | · | · |
| `D5: expande — no` | 5 (3:2) | · | · | · |
| `D5: no — poda` | · | · | 2 (0:1) | · |
| `D5: no — refactoriza` | 2 (0:2) | 1 (0:1) | 1 (0:1) | · |
| `D6.cierre: truncado — valor_aprendido` | 4 (2:2) | · | · | · |
| `D6.longitud: ? — secuencia` | 1 (0:1) | · | · | · |
| `D6.longitud: secuencia — un_paso` | 11 (11:0) | 2 (2:0) | 3 (2:1) | · |
| `D7: ? — ninguna` | · | · | · | 1 (1:0) |
| `D7: filtro — ninguna` | 22 (19:0) | · | 6 (3:2) | 5 (4:1) |

## horizonte

| Arco | ? | corto | largo | mixto |
|---|---|---|---|---|
| `D0: ? — no` | 3 (0:0) | · | · | · |
| `D0: ? — sí` | 3 (0:3) | · | · | · |
| `D0: no — sí` | 295 (26:232) | 25 (2:19) | 13 (0:13) | 8 (0:8) |
| `D1: ? — generada` | · | · | 1 (1:0) | · |
| `D1: ? — mezcla` | 1 (0:1) | · | · | · |
| `D1: generada — mezcla` | 8 (0:4) | · | · | · |
| `D1: generada — real_guardada` | 41 (13:18) | · | · | 1 (1:0) |
| `D1: generada — ruido` | 2 (2:0) | · | · | · |
| `D1: mezcla — real_guardada` | 11 (6:0) | · | · | · |
| `D1: na — ruido` | 2 (0:0) | · | · | · |
| `D2: ? — anclado_real` | 1 (0:1) | · | · | · |
| `D2: ? — mezcla` | 3 (3:0) | · | · | · |
| `D2: anclado_real — condicionado` | 1 (0:0) | · | · | · |
| `D2: anclado_real — libre` | 6 (4:2) | · | · | · |
| `D2: anclado_real — mezcla` | 4 (3:0) | · | · | · |
| `D2: anclado_real — na` | 3 (1:2) | · | · | 1 (1:0) |
| `D2: condicionado — libre` | 8 (7:0) | · | · | · |
| `D2: condicionado — mezcla` | 2 (0:1) | · | · | · |
| `D2: condicionado — na` | 3 (2:1) | · | · | · |
| `D2: libre — mezcla` | 1 (0:0) | · | · | · |
| `D2: libre — na` | 8 (2:2) | · | · | · |
| `D2: mezcla — na` | 2 (1:0) | · | · | · |
| `D4: ? — busqueda_verificada` | 2 (2:0) | · | · | · |
| `D4: ? — causa_conocida` | 5 (4:0) | · | · | · |
| `D4: ? — etiqueta_real` | 2 (1:0) | · | · | · |
| `D4: ? — maestro` | 8 (3:3) | · | · | · |
| `D4: autosupervisada — causa_conocida` | · | 1 (1:0) | · | · |
| `D4: causa_conocida — etiqueta_real` | 2 (1:1) | · | · | · |
| `D4: causa_conocida — maestro` | 6 (2:4) | · | · | · |
| `D4: critico — etiqueta_real` | 1 (1:0) | · | · | · |
| `D4: critico — na` | 1 (1:0) | · | · | · |
| `D4: critico — recompensa_tarea` | · | · | · | 1 (1:0) |
| `D4: etiqueta_real — maestro` | 1 (0:1) | · | · | · |
| `D4: na — recompensa_tarea` | · | · | 3 (0:3) | · |
| `D5: ? — expande` | 1 (0:1) | · | · | · |
| `D5: expande — no` | 5 (3:2) | · | · | · |
| `D5: no — poda` | 2 (0:1) | · | · | · |
| `D5: no — refactoriza` | 4 (0:4) | · | · | · |
| `D6.cierre: truncado — valor_aprendido` | 2 (2:0) | · | 1 (0:1) | 1 (0:1) |
| `D6.longitud: ? — secuencia` | 1 (0:1) | · | · | · |
| `D6.longitud: secuencia — un_paso` | 15 (14:1) | · | · | 1 (1:0) |
| `D7: ? — ninguna` | 1 (1:0) | · | · | · |
| `D7: filtro — ninguna` | 19 (13:3) | · | 7 (7:0) | 7 (6:0) |

## observacion

| Arco | ? | estado | imagen | mixto | simbolica | texto |
|---|---|---|---|---|---|---|
| `D0: ? — no` | · | · | 3 (0:0) | · | · | · |
| `D0: ? — sí` | · | · | · | 2 (0:2) | · | 1 (0:1) |
| `D0: no — sí` | 19 (5:12) | 57 (7:40) | 177 (11:145) | 3 (0:3) | 40 (0:36) | 45 (5:36) |
| `D1: ? — generada` | · | · | · | · | · | 1 (1:0) |
| `D1: ? — mezcla` | · | 1 (0:1) | · | · | · | · |
| `D1: generada — mezcla` | · | 3 (0:0) | 5 (0:4) | · | · | · |
| `D1: generada — real_guardada` | 1 (0:1) | · | 31 (10:12) | · | · | 10 (4:5) |
| `D1: generada — ruido` | · | · | 2 (2:0) | · | · | · |
| `D1: mezcla — real_guardada` | · | 1 (1:0) | 5 (4:0) | · | 4 (0:0) | 1 (1:0) |
| `D1: na — ruido` | · | · | 2 (0:0) | · | · | · |
| `D2: ? — anclado_real` | · | · | 1 (0:1) | · | · | · |
| `D2: ? — mezcla` | · | · | 3 (3:0) | · | · | · |
| `D2: anclado_real — condicionado` | · | · | · | · | · | 1 (0:0) |
| `D2: anclado_real — libre` | · | 2 (2:0) | 4 (2:2) | · | · | · |
| `D2: anclado_real — mezcla` | · | · | 4 (3:0) | · | · | · |
| `D2: anclado_real — na` | · | · | 4 (2:2) | · | · | · |
| `D2: condicionado — libre` | · | · | 2 (2:0) | · | · | 6 (5:0) |
| `D2: condicionado — mezcla` | · | · | 2 (0:1) | · | · | · |
| `D2: condicionado — na` | · | 1 (1:0) | 2 (1:1) | · | · | · |
| `D2: libre — mezcla` | · | · | 1 (0:0) | · | · | · |
| `D2: libre — na` | · | · | 4 (2:2) | · | 4 (0:0) | · |
| `D2: mezcla — na` | · | · | 2 (1:0) | · | · | · |
| `D4: ? — busqueda_verificada` | · | · | · | · | · | 2 (2:0) |
| `D4: ? — causa_conocida` | · | · | 5 (4:0) | · | · | · |
| `D4: ? — etiqueta_real` | · | · | 2 (1:0) | · | · | · |
| `D4: ? — maestro` | · | · | 8 (3:3) | · | · | · |
| `D4: autosupervisada — causa_conocida` | · | · | 1 (1:0) | · | · | · |
| `D4: causa_conocida — etiqueta_real` | · | · | 2 (1:1) | · | · | · |
| `D4: causa_conocida — maestro` | · | · | 6 (2:4) | · | · | · |
| `D4: critico — etiqueta_real` | · | · | 1 (1:0) | · | · | · |
| `D4: critico — na` | · | · | 1 (1:0) | · | · | · |
| `D4: critico — recompensa_tarea` | · | · | 1 (1:0) | · | · | · |
| `D4: etiqueta_real — maestro` | · | · | · | · | · | 1 (0:1) |
| `D4: na — recompensa_tarea` | · | · | · | · | · | 3 (0:3) |
| `D5: ? — expande` | · | · | · | · | · | 1 (0:1) |
| `D5: expande — no` | · | · | 2 (0:2) | · | · | 3 (3:0) |
| `D5: no — poda` | · | · | · | · | · | 2 (0:1) |
| `D5: no — refactoriza` | · | · | · | 1 (0:1) | 3 (0:3) | · |
| `D6.cierre: truncado — valor_aprendido` | · | · | 4 (2:2) | · | · | · |
| `D6.longitud: ? — secuencia` | · | · | 1 (0:1) | · | · | · |
| `D6.longitud: secuencia — un_paso` | · | 4 (3:1) | 10 (10:0) | 2 (2:0) | · | · |
| `D7: ? — ninguna` | · | 1 (1:0) | · | · | · | · |
| `D7: filtro — ninguna` | · | 12 (10:1) | 9 (9:0) | · | · | 12 (7:2) |
