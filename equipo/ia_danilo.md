# Bitácora de IA de Danilo · Bodega

Pedí apoyo para adelantar la parte individual y preparar la exposición. Estas son las comprobaciones que ejecutó el asistente con Python sobre la copia del equipo, a partir del commit `26bf1e4`.

| Qué le pedí | Qué me respondió | Cómo comprobé que era correcto |
|---|---|---|
| Revisar el ejercicio de predicción de la semana 2. | Después del evento 8 del nivel 1, G2 vuelve al estado anterior. | La traza hasta el evento 9 muestra «retrocede», línea 25 de `g2_con_hilo.py`, después de que termina la llamada de la línea 24. |
| Preparar otros dos cortes de la traza para practicar. | Después del 12 viene otro avance. Después del 15 se intenta repetir un acomodo. | En `semana2/trazar.py bodega 1 g2 16`, el evento 13 registra el empuje al norte (línea 23) y el 16 registra el rechazo (línea 27). |
| Buscar una poda concreta para explicar en la película. | En el capítulo 3 del nivel 2, evento 2, la primera regla descarta un empuje al este. | La traza registra la regla en la línea 56. Al consultar la decisión del mundo, la caja está en fila 4, columna 5 y acabaría en columna 6, en una esquina fuera del muelle. |
| Revisar si las dos reglas conservan las soluciones. | Ninguna descartó una solución en los cuatro niveles probados. | `python semana3/probar_regla.py bodega 1 2 3 4` recorre el árbol de G2 y comprueba qué había debajo de cada decisión que G3 descartaría. Las dos reglas obtuvieron «bien» en cada nivel. |
| Preparar la comparación que pide el profesor. | En el nivel 3, G3 ahorra 135 avances y 324 tropiezos frente a G2. | Al ejecutar `python equipo/correr.py tabla`, G2 dio 212 pasos y 335 tropiezos. G3 dio 77 y 11, con 48 podas. Ambas encontraron una solución. |
| Identificar dónde practicar en el nivel de la película. | G2 tropieza en el evento 2 y G3 poda en ese mismo número de evento. | `python semana4/momentos.py bodega` ubica ambos eventos. Las trazas muestran que G2 aplica el empuje y comprueba la esquina, mientras G3 la prevé. |

## Una poda explicada

Si se empuja esa caja hacia la derecha, llega a una esquina que no es muelle. Para sacarla habría que empujarla desde detrás, y en las posiciones necesarias hay pared. Como Pixie solo puede empujar, esa caja nunca completaría el despacho. La regla descarta ese empuje antes de moverla. El evento siguiente, el 3, intenta otra opción y tropieza por repetir un acomodo.

## Práctica personal de la semana 2

Queda por registrar una predicción equivocada hecha por Danilo antes de revelar la respuesta, con la razón del error. Los resultados anteriores son comprobaciones del asistente.
