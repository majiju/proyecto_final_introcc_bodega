# Informe del equipo: bodega

Integrantes: Mateo Ramirez Henao, Heidan Camilo Ceballos, Camila Andrea Garcia y Maria Jose Gaitan.

## 1. El mundo

En *La bodega*, Pixie debe despachar la carga: dejar **cada caja sobre un muelle de carga**. Las cajas no se cargan, solo se **empujan**, una casilla a la vez y hacia adelante. Pixie no puede halarlas, ni empujar dos cajas juntas, ni pasar por encima de ellas, y el turno alcanza para un número contado de empujes (5, 9, 11 y 11 según el nivel).

* Un **estado** es una foto de la bodega: dónde está cada caja, dónde está Pixie y qué empujes ya se hicieron.
* Una **decisión** es un empuje: qué caja y hacia qué lado.
* El mundo rechaza un estado con cuatro frases: «una caja quedó arrinconada fuera del muelle», «volvió a un acomodo que ya tuvo», «se acabó el turno sin despachar» y «la carga quedó trabada».
* Una caja en una **esquina que no es muelle** ya no se puede mover nunca más, porque Pixie no tiene dónde pararse para empujarla.

En los cuatro niveles la única solución usa todo el turno (5, 9, 11 y 11 empujes), así que no sobra ningún empuje.

Entregamos tres generaciones del mismo agente, que hallan la misma solución y solo cambian en **cuándo** preguntan si una decisión rompió una regla: la **generación 1** al final, la **generación 2** después de cada decisión y la **generación 3** antes de cada decisión, con dos reglas propias.

## 2. El árbol a mano

![Árbol del nivel 1](arbol_nivel1.jpg)

Nodos sin contar la raíz: **9**. Pasos de la generación 2 en el nivel 1: **9**.

Cada nodo es una decisión tomada, y cada decisión tomada es un paso de la generación 2, por eso los dos números coinciden. Las **12 equis** del árbol son los 12 tropiezos (decisiones rechazadas). La traza completa tiene **31 eventos** (9 avanza, 12 tropieza, 9 retrocede y 1 solución) y la pila máxima es 5, porque la solución usa los 5 empujes del turno.

## 3. Las reglas

**Regla 1.** Si la caja que empujo queda en una esquina que no es muelle, entonces esa decisión no lleva a ninguna solución.

Por qué es verdadera: una caja solo se empuja, y para empujarla hacia un lado Pixie tiene que pararse en el lado contrario. En una esquina, el lado contrario a cada dirección posible es pared: no hay dónde pararse, y empujar contra la pared no mueve nada. La caja queda quieta para siempre. Como despachar la carga exige todas las cajas sobre un muelle y esa casilla no es muelle, ninguna continuación termina bien. La condición «no es muelle» importa: si la esquina fuera muelle, la caja ya estaría en su destino.

**Regla 2.** Si la suma de los empujes mínimos que necesita cada caja para llegar a un muelle es mayor que los empujes que quedarán después de este, entonces esa decisión no lleva a ninguna solución.

Por qué es verdadera: cada empuje mueve una sola caja una sola casilla. Para llevar una caja a un muelle hacen falta, como mínimo, tantos empujes como la distancia entre las dos casillas (filas más columnas), aunque no haya paredes en el camino. Sumando las cajas, ese es el mínimo de empujes que faltan. Si faltan más de los que le quedan al turno, es imposible terminar. Se compara con `quedan - 1` porque la decisión que se evalúa gasta un empuje. Si dos cajas comparten el muelle más cercano, la cuenta se queda corta y nunca larga: la regla puede podar tarde, pero nunca poda de más.

Ejemplo (nivel 2, capítulo 3, evento 9): quedan 4 empujes, así que después de este quedarían 3. Las dos cajas quedarían a 3 y a 1 empuje del muelle más cercano, y faltan 3 + 1 = 4. Como 4 > 3, la regla poda.

**Lo que mostró el probador** (`python semana3/probar_regla.py bodega 1 2 3 4`): en los cuatro niveles el veredicto fue «bien» para cada regla y para las dos juntas, es decir, ninguna descartó una decisión con una solución debajo. En el nivel 3, la regla 1 hace 135 podas y evita 135 tropiezos, y la regla 2 hace 37 podas, evita 135 pasos y 313 tropiezos. Probamos además una regla falsa a propósito («si la caja queda pegada a una pared, no sirve») y el probador la marcó FALSA, porque una caja contra una pared todavía puede deslizarse hasta un muelle.

## 4. La tabla

| Nivel | Generación | Soluciones | Pasos | Tropiezos | Podas |
|---|---|---|---|---|---|
| 1 | G1 a ciegas | 1 | 62 | 30 | 0 |
| 1 | G2 con hilo | 1 | 9 | 12 | 0 |
| 1 | G3 el inspector de bodega | 1 | 9 | 1 | 11 |
| 2 | G1 a ciegas | 1 | 3.774 | 2.182 | 0 |
| 2 | G2 con hilo | 1 | 76 | 125 | 0 |
| 2 | G3 el inspector de bodega | 1 | 60 | 11 | 82 |
| 3 | G1 a ciegas | 1 | 48.947 | 30.886 | 0 |
| 3 | G2 con hilo | 1 | 212 | 335 | 0 |
| 3 | G3 el inspector de bodega | 1 | 77 | 11 | 48 |
| 4 | G1 a ciegas | 1 | 138.321 | 80.511 | 0 |
| 4 | G2 con hilo | 1 | 1.051 | 1.785 | 0 |
| 4 | G3 el inspector de bodega | 1 | 361 | 31 | 525 |

Qué muestran los números:

1. **Las tres generaciones hallan lo mismo:** 1 solución en cada nivel. Los atajos no pierden nada. Si la generación 3 diera otro número, una de sus reglas estaría mal.
2. **La distancia entre la generación 1 y la 2 crece con el nivel:** en el nivel 3, la generación 2 hace 212 pasos y la 1 hace 48.947, unas 231 veces más. La generación 1 pregunta por las reglas solo al final y sigue bajando por ramas ya perdidas. La 2 las corta apenas se rompe una regla.
3. **La generación 3 tropieza mucho menos que la 2** (en el nivel 3, 11 tropiezos contra 335) y hace podas. En el nivel 1 los pasos no bajan, porque el árbol es muy pequeño y las reglas solo cambian tropiezos por podas. Desde el nivel 2 la regla 2 sí ahorra pasos (16 en el nivel 2, 135 en el 3 y 690 en el 4).

## 5. Lo que salió mal

**Dos personas hicieron las voces y la película al mismo tiempo.** Mateo y Heidan generaron los 10 audios del narrador y armaron la película por separado, con los mismos nombres de archivo. Al subir, `git pull` avisó de conflictos («both added» en los audios y «both modified» en la película). Lo detectamos porque git no dejó terminar la unión y mostró los archivos en rojo. Lo corregimos quedándonos con una sola versión de los audios y de la película (con `git checkout --ours`), conservando el resto del trabajo del otro, volviendo a armar la película y comprobando con `python semana4/revisar_entrega.py bodega`. Lección: asignar **una sola persona** a las voces y a la película, y avisar antes de subir.

**Los audios quedaron con la extensión duplicada.** Los MP3 se descargaron como `g1_e000.mp3.mp3` porque el Explorador de Windows escondía la extensión, y `revisar_guion.py` decía «0 de 10 lineas tienen audio». Lo detectamos al comparar ese resultado con `dir equipo\voces`. Lo corregimos quitando el `.mp3` repetido de los diez archivos. Desde entonces activamos «Extensiones de nombre de archivo» en el Explorador.
