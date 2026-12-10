# Bitácora de IA de Heidan · Bodega

**Integrante:** Heidan
**Mundo:** La bodega
**IA que usé:** Claude (de Anthropic), en una conversación larga de la aplicación claude.ai, durante varios días de diciembre de 2026. Para las voces del narrador usé ElevenLabs.

**Nota de transparencia:** esta bitácora reemplaza una versión anterior que se había hecho con la cuenta de IA de un amigo y quedó guardada con otro nombre. La rehice con mis propias consultas, que son las que aparecen aquí.

## Cómo usé la IA (y qué hice yo)

* Le pedí que me **explicara** cada paso antes de darme los comandos. Los comandos los ejecuté yo en mi computador y comparé lo que salía con lo que la IA decía que debía salir.
* La IA **escribió un borrador** de las 10 frases del guion del narrador y una guía de estudio en PDF para la exposición. El guion lo revisé con `python semana4/revisar_guion.py bodega`, cambié las comas finales por puntos y lo escuché en la película.
* Las voces las generé yo en ElevenLabs con las frases de `equipo/voces/guion.txt`, y las renombré con los nombres exactos que pide el programa.
* El árbol del nivel 1 lo dibujé yo a mano, y lo comparé con la traza del computador.
* La IA no decidió nada del grupo: las reglas, la tabla y la película las revisé con los programas de la guía.

---

# Semana 2

**Mundo:** La bodega (nivel 1)

## Ejercicio de predicción (paso 3)

* **Qué hice:** corrí la traza de la generación 2 hasta el evento 8 (`python semana2/trazar.py bodega 1 g2 8`) y después completa. Me pidieron predecir el evento 9 y qué línea de `g2_con_hilo.py` lo produce.
* **Dónde fallé:** no entendía si al agente le quedaban más opciones en ese piso. Además me confundí con la palabra «piso»: pregunté si se refería al piso del **nivel** o al piso de la **decisión**.
* **Qué ocurrió realmente:** el evento 9 es un `retrocede` (línea 25). Un «piso» es la cantidad de decisiones tomadas y todavía no deshechas (las barras `|` de la traza), y no tiene que ver con el nivel del juego. El estado que quedó en el evento 8 tenía solo dos opciones (las de los eventos 2 y 8), y las dos ya se habían probado. Por eso se terminó el ciclo `for` de la línea 19, terminó la llamada recursiva de la línea 24 y se ejecutó la línea 25.
* **Por qué fallé:** leí «piso» como «nivel» y no conté las opciones que ya se habían probado en ese piso. Para saber si quedan opciones hay que contar cuántas decisiones dejaron un solo evento en el piso de abajo (un `avanza` o un `tropieza`) y compararlas con el total de opciones del estado.

## Regla de poda propuesta (tarea)

Mi primera versión fue: «Si la caja se atasca en la nueva casilla, entonces esa decisión no lleva a ninguna solución». La IA me dijo que era verdadera pero que faltaba precisar que «atascada» no es cualquier esquina, sino una esquina que **no es muelle**. Quedó así:

> **Si** la caja que empujo queda en una esquina que no es muelle, **entonces** esa decisión no lleva a ninguna solución.

---

# Semana 3

**Mundo:** La bodega (nivel 2)

## Análisis de una poda en la película (tarea)

* **Poda elegida:** capítulo 3, evento 2. La etiqueta dice «Regla 1: la caja queda arrinconada fuera de un muelle» (línea 56 de `g3_bodega.py`).
* **Qué intentó hacer el agente:** empujar al este la caja de la fila 4, columna 5. La caja habría quedado en la fila 4, columna 6, una esquina con pared al norte y al este, y esa casilla no es muelle.
* **Por qué esa decisión no llevaba a ninguna solución:**
  1. Una caja solo se empuja, y para empujarla hacia un lado Pixie tiene que pararse en el lado contrario.
  2. En una esquina, el lado contrario a cada dirección posible es pared: no hay dónde pararse, y empujar contra la pared no mueve nada. La caja queda quieta para siempre.
  3. Despachar la carga exige todas las cajas sobre un muelle, y esa casilla no es muelle, así que ninguna continuación termina bien.
  4. La condición «no es muelle» importa: si la esquina fuera muelle, la caja ya estaría en su destino.

## La regla 2: no alcanzan los empujes (capítulo 3, evento 9)

> **Si** la suma de los empujes mínimos que necesita cada caja para llegar a un muelle es mayor que los empujes que quedarán después de este, **entonces** esa decisión no lleva a ninguna solución.

* **Ejemplo con números (nivel 2):** se evalúa empujar al oeste la caja de la fila 4, columna 5. Llevo 5 de 9 empujes, así que quedan 4, y después de este quedarían 3. Las cajas quedarían a 3 y a 1 empuje del muelle más cercano, así que faltan 3 + 1 = 4 empujes. Como 4 > 3, la regla poda.
* **Por qué es verdadera:**
  1. Cada empuje mueve una sola caja una sola casilla.
  2. Para llevar una caja a un muelle hacen falta, como mínimo, tantos empujes como la distancia (filas + columnas), aunque no haya paredes en el camino.
  3. Sumando las cajas, ese es el mínimo de empujes que faltan. Si faltan más de los que le quedan al turno, es imposible terminar.
  4. Se compara con `quedan - 1` porque la decisión que se evalúa gasta un empuje.
  5. Si dos cajas comparten el muelle más cercano, la cuenta se queda corta y nunca larga. Entonces la regla puede podar tarde, pero nunca poda de más.

## Qué mostró el probador (`python semana3/probar_regla.py bodega`)

| Nivel 3 | Podas | Pasos que evita | Tropiezos que evita | Veredicto |
|---|---|---|---|---|
| Regla 1 | 135 | 0 | 135 | bien |
| Regla 2 | 37 | 135 | 313 | bien |
| Las dos juntas | 48 | 135 | 324 | bien |

El probador dijo «Ninguna regla descartó una solución en los niveles probados». Eso no demuestra que las reglas sean verdaderas: lo que las demuestra son los argumentos de arriba.

## Una regla falsa a propósito

Cambié temporalmente la regla 1 por una versión más ambiciosa: «si la caja queda pegada a una pared que no es muelle, no sirve». El probador la marcó **FALSA**, porque descartaba un empuje por el que sí había una solución. Una caja contra una pared todavía se puede empujar a lo largo de ella hasta un muelle, y solo en una esquina no se puede mover. Después devolví el archivo con `git restore equipo/g3_bodega.py`.

---

# Semana 4

## Los eventos del guion

El guion tiene 10 frases en estos eventos (capítulo, evento): (1, 0), (1, 2), (1, 7), (2, 0), (2, 2), (2, 221), (3, 0), (3, 2), (3, 9) y (3, 157). Incluye tropiezos, dos podas (una por cada regla) y las dos soluciones. Los momentos que reconocí en la película son el tropiezo del capítulo 2, evento 2; el retroceso del capítulo 2, evento 20; y la poda del capítulo 3, evento 2.

## Una explicación que fallé

* **La pregunta:** ¿por qué la frase del capítulo 1, evento 7, dice «cuatro empujes después» y no «seis»?
* **Lo que respondí:** «porque para este capítulo no ha hecho podas».
* **Qué ocurre realmente:** la generación 1 hace 6 empujes antes de preguntar (eventos 1 a 6), pero el error ocurre en el segundo empuje, que deja una caja arrinconada. Después del error hay cuatro empujes más (eventos 3 a 6), y recién en el evento 7 la generación 1 pregunta y tropieza.
* **Por qué fallé:** es cierto que el capítulo 1 no tiene podas, pero eso no tiene relación con la pregunta. Mezclé dos ideas distintas y no conté los eventos entre el error y el momento en que se descubre.

---

# Resumen de uso de IA (entrega final)

| Qué le pedí | Qué me respondió | Cómo comprobé que era correcto |
|---|---|---|
| Que me ayudara a entender el `MANUAL_PILOTO.md`, porque no entendía nada | Un resumen: Pixie en la cueva, tres generaciones del agente, una película con narrador y el orden de trabajo | Corrí `python correr.py` dentro de `ejemplo_cueva` y salieron 486, 68 y 15 pasos, los mismos que dice el manual |
| Por qué `correr.py` no se reconocía como comando | Que es un archivo de Python: hay que escribir `python correr.py` desde la carpeta `ejemplo_cueva` | Lo corrí así y salieron las tres generaciones y el archivo `cueva_sala_nivel3.html` |
| Por qué fallaba `python semana2/trazar.py bodega` | Que mi copia estaba desactualizada y faltaban `semana2` y `equipo`: había que hacer `git pull` del repositorio del equipo y del curso | Con `dir` aparecieron `equipo`, `semana2`, `semana3` y `semana4`, y el comando ya corrió |
| Qué significa un «piso» en la traza y por qué mi árbol coincidía o no | Que el piso es el número de decisiones tomadas, no el nivel; que `avanza` es un nodo, `tropieza` una equis y `retrocede` sube un piso | Comparé mi árbol dibujado a mano con la salida de `python semana2/trazar.py bodega`: 9 nodos, 12 equis, 31 eventos y pila máxima 5 |
| Qué cambia entre la generación 1 y la 2 | Que `viola` pasa del caso base al ciclo, justo después de `aplicar` | Corrí `git diff --no-index` entre `g1_a_ciegas.py` y `g2_con_hilo.py` y vi esas líneas en rojo y en verde |
| Que me ayudara a escribir mi primera regla de poda | Que pasara de «si la caja se atasca» a «esquina que no es muelle», usando `mundo.mover` y `mundo.arrinconada` | En la consola de la semana 1, `[mundo.arrinconada(caso, mundo.mover(c, l)) for (c, l) in opciones]` dio `[False, False, False, True]`, o sea una sola opción cortada |
| Que me explicara qué comprueba el probador de reglas | Que recorre el árbol de la generación 2 y avisa si una regla descartó una decisión con solución debajo; que un `bien` no demuestra la regla | Corrí `python semana3/probar_regla.py bodega` y salió `bien` en todo, y probé una regla falsa, que el probador marcó como FALSA |
| Que me ayudara a predecir la fila de la generación 3 en la tabla | Que a los 212 pasos y 335 tropiezos de la generación 2 había que restarles lo que evitan las reglas (135 y 324), dando 77 pasos y 11 tropiezos | Con `type equipo\tabla.txt` la fila 3 de la generación 3 mostró 77 pasos, 11 tropiezos y 48 podas |
| Que me escribiera un borrador del guion del narrador | Diez frases con el formato (capítulo, evento, frase), cada una con un porqué | Corrí `python semana4/revisar_guion.py bodega`: salieron 10 líneas, cada frase en su evento, y después de generar los audios decía «10 de 10 lineas tienen audio» |
| Si afectaban los símbolos raros que salían en la terminal (`├ºn`) | Que es solo cómo la terminal de Windows muestra las tildes y que había que copiar las frases del Bloc de notas; y que mis frases terminaban en coma en vez de punto | En la salida del programa las tildes se veían bien, y cambié las comas por puntos en `guion.py` |
| Por qué el programa no encontraba los audios | Que se llamaban `g1_e000.mp3.mp3` y había que quitar el `.mp3` repetido con un comando | `dir equipo\voces` y después `revisar_guion.py` dijeron «10 de 10 lineas tienen audio» |
| Qué hacer con el conflicto de git al subir las voces, porque un compañero también había subido | Quedarme con mis voces y mi película con `git checkout --ours`, conservando lo que él agregó | Después de armar la película otra vez, `revisar_entrega.py` dijo que todo lo guardado estaba subido |
| Por qué `revisar_entrega.py` seguía marcando FALTA en la tabla | Que mi tabla era la correcta y que parecía una diferencia en los saltos de línea de Windows (es una hipótesis de la IA, que el profesor no confirmó) | Comparé las 12 filas de `type equipo\tabla.txt` con los números que daba el programa y coincidieron |
| Una guía de estudio en PDF para la exposición | Un PDF con vocabulario, código explicado, árbol, reglas, fotogramas de la película y preguntas de práctica | La uso para estudiar; las cifras salen de mi propia tabla y de mi traza, y las voy a contrastar corriendo los programas antes de exponer |

## Lo que no comprobé

* La explicación de por qué `revisar_entrega.py` marca FALTA en la tabla en Windows es una hipótesis de la IA y no está confirmada.
* Que la regla 1 y la regla 2 no descarten ninguna solución en otros mundos o niveles que no probé: lo respaldan los argumentos escritos arriba y el probador en los cuatro niveles de mi bodega, pero nada más.
