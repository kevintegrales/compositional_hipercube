# Informe (versión preliminar) · El hipercubo del paquete

> Borrador conciso para lectura rápida. Etiquetas de certeza como en el capítulo: **establecido**, **sugerido**, **conjetura**.
> Las cifras vienen de `verificacion/verificacion.csv` (190 verificadas, 1 corregida, 0 no encontradas). Las del capítulo no se verificaron en la Fase 5.

## 1. Cobertura
- Corpus: 106 papers revisados, 59 incluidos (53 con contrastes de piezas, 6 solo de eje). De ellos salen 305 condiciones y 484 comparaciones.
- **14 de 64 vértices** tienen evidencia firme; 34 solo la tienen ambigua (algún bit es «?») y 16 ninguna.
- **5 de 192 aristas** tienen una ablación limpia (distancia 1, sin confusores relevantes), con 44 contrastes limpios en total. Otros 62 contrastes solo cambian confusores (distancia 0).

| Pieza | Contrastes limpios | Aristas limpias |
|---|---|---|
| 1 Capacidad | 2 | 1 |
| 2 Geometría | 2 | 1 |
| 3 Pérdida | 34 | 1 |
| 4 Modos | 3 | 1 |
| 5 Redondeo | 3 | 1 |
| 6 Identidad | 0 | 0 |

Peor cubierta: la **6 Identidad** (ningún contraste; el único candidato, el conteo con SimHash, también cambia la capacidad). Le siguen la 1, la 2, la 4 y la 5, cada una con una sola arista.
La pieza 3 parece bien cubierta, pero sus 34 contrastes son una sola arista (000000–001000), repetida en seis papers.

## 2. Contrastes limpios más informativos
1. **Pérdida (000000→001000), establecido.** CE gana en la mayoría de los casos en línea: TD-MPC2, 54,2 frente a 49,6 (Fig. 9, 80 tareas; leído del texto de la figura); crítico de LLM, 15,88→18,74 (Start Classifying, Tabla 1a). En offline el resultado es mixto o adverso (Zhang et al., Tablas 1–3).
2. **Modos (000000→000100), establecido.** MoP-JEPA, K=6 cabezas frente a K=1 con parámetros igualados: Energy Score 2,0766 frente a 2,8426 (Tabla 2; menos es mejor).
3. **Redondeo (100000→100010), establecido pero mixto.** Gaussian-VAE-VQ, mismo VAE con control de tasa, con y sin redondeo: a 1,00 bpp, 32,75 dB (rFID 0,294) frente a 32,47 dB (rFID 0,322); a 0,25 bpp, 28,05 frente a 27,61 dB con rFID casi igual. El efecto es pequeño y mide reconstrucción, no rollouts.
4. **Capacidad (000000→100000), establecido.** Mismo VAE, media frente a muestra con 4,26 bits: 32,92 dB frente a 32,61 dB, con el mismo rFID (0,46) (Tabla 16). Garrido et al. (sin restricción frente a esparso) solo tiene la dirección en figura.
5. **Geometría (101110→111110), establecido, solo figura.** DCWM: one-hot frente a vectores FSQ; la diferencia aparece solo en una tarea (Humanoid Walk, Fig. 4).

## 3. Discrepancias con el capítulo (Tabla 1 y Figura 20)
- **Meyer et al.** no aísla la geometría: one-hot frente a vector cambia 2 o 3 bits (geometría, pérdida y quizá redondeo). Sus rollouts propagan códigos válidos, así que el redondeo vale 1.
- **Garrido et al.** aísla el redondeo más que la capacidad: VQ y continuo con ruido o esparsidad tienen ambos capacidad limitada. Sus contrastes son «sugerido» porque los niveles de capacidad no están igualados.
- **I-JEPA**: el ancho del predictor es tamaño del modelo, no capacidad (Figura 20 lo marca como pieza 1).
- **MAR** no aísla la pérdida: las variantes VQ dejan sin decidir la geometría y el redondeo.
- **MoP-JEPA**: la cifra «≈0,85 frente a 0,02–0,09» **no aparece** en la versión de arXiv leída (v3, titulada «Branch-JEPA»). Lo que sí está verificado es la Tabla 2.
- **Mao et al.**: según la extracción, el «hasta 12 %» es el máximo en un solo benchmark (Stylized), en puntos absolutos; no se verificó en la Fase 5.
- **Nuevo:** en potenciales interatómicos, regresionar la energía gana a HL-Gauss en casi todas las métricas, contra la idea de que clasificar siempre ayuda (sugerido).
- **Pieza 5:** la «firma» (ventaja que crece con el horizonte) no tiene un contraste limpio; Orbis y Discrete-JEPA la sugieren, con confusores.

## 4. Vértices sin evidencia que parecen prometedores (conjetura)
- **100100 (capacidad + modos, sin redondeo ni geometría one-hot):** K cabezas o mezcla sobre un latente continuo con ruido calibrado. Debería conservar la elección entre futuros sin pagar el costo de lo discreto (conjetura).
- **101100 (capacidad + CE + modos, sin redondeo):** discreto «blando» con clasificación y muestreo; separaría el redondeo del resto del paquete (conjetura).
- **000001 / 100001 (identidad sobre una clave auxiliar, estado continuo):** la única vía para probar la pieza 6 sin discretizar el estado (conjetura).

## 5. Experimento que llenaría el hueco principal
Un diseño factorial como el del capítulo VI.2, **con identidad exacta como factor**: representación (continua o discreta) × capacidad (libre o igualada con ruido calibrado) × pérdida (MSE o CE) × entorno (con o sin azar) × horizonte (1 o 30 pasos), más la geometría dentro de lo discreto.
Para la pieza 6, aplicarlo a NLI frente a LPN con un tercer brazo continuo con ruido calibrado y una clave discreta auxiliar para comparar por igualdad (conjetura).
Si la ventaja de NLI no se recupera en el brazo continuo, apuntaría a la identidad exacta; en NLI, además, el extractor no encontró operaciones por igualdad de tokens, así que esa hipótesis sigue abierta.

## Limitaciones
Muchas comparaciones usan figuras sin cifras (101 de 484) y muchas condiciones dejan bits en «?» (92 de 305), por lo que la cobertura real puede ser mayor que la limpia. Los papers de 2026 no fueron contrastados con otras fuentes.
