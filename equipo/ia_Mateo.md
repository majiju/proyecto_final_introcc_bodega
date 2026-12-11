# Bitácora individual - Semana 2
**Integrante:** Mateo
**Mundo:** La bodega (nivel 1)

## Ejercicio de predicción 
* **Números probados:** 3, 8 y 11.
* **Predicción fallida (Evento 8 al 9):** Al detenerme en el evento 8 (`tropieza: una caja quedó arrinconada fuera del muelle`, en pila 1), predije que el evento 9 sería un `avanza` (línea 23) o un nuevo `tropieza` (línea 27) probando otro empuje desde ese mismo nivel.
* **Qué ocurrió realmente:** El evento 9 fue un `retrocede` producido por la **línea 25** de `g2_con_hilo.py`, devolviendo la pila a 0.
* **Por qué fallé:** En el estado del evento 8 ya se habían probado todas las opciones disponibles dentro del ciclo `for` de la línea 19 para esa rama. Al terminar el ciclo sin más opciones posibles, la llamada recursiva finalizó y ejecutó `bit.registrar("retroceder", estado)` en la línea 25 para volver a la raíz(hilo) antes de probar el empuje siguiente

## Regla de poda: propuesta en cada g3 ,se poda, se denomina la regla 1 
Si al empujar una caja hacia una casilla que no es un muelle esta queda contra dos paredes formando esquina, entonces ese movimiento se descarta sin explorar más por esa rama.

---

# Bitácora individual - Semana 3
**Integrante:** Mateo
**Mundo:** La bodega (nivel 2)

## Análisis de una poda en la película (Tarea 2)
* **Regla que produjo la poda:** `Regla 1: la caja queda arrinconada fuera de un muelle.`
* **Qué intentó hacer el agente:** Pixie evaluó empujar una caja hacia una casilla pegada a dos paredes perpendiculares (una esquina) donde no hay ningún muelle de destino y en dicho caso se le debio aplicar la regla, para eso se hicieron(evitar tropiezos que "siempre" se daran).
* **Por qué esa decisión no llevaba a ninguna solución:** En *La bodega* las cajas solo se pueden empujar (cuando quedan contra dos muros pixie tendria que empujar la caja sobre la pared debido a que para empujarla hacia un lado Pixie tiene que pararse en el lado contrario y en dicho caso es imposible). Si una caja cae en esa esquina, queda completamente bloqueada para el resto de la partida y nunca podrá llegar a su muelle por lo cual se toma como regla y para los g2 y g3 este paso se tomara como un camino incorrecto(generaria tropiezos).

---

# Resumen de uso de IA (Entrega Final)

| Qué le pedí | Qué me respondió | Cómo comprobé que era correcto |
|---|---|---|
| Que me explicara por qué en `g2_con_hilo.py` el evento 9 fue un `retrocede` en lugar de otro `avanza` | Que al agotarse las opciones del ciclo `for` (línea 19) en el evento 8, la recursión terminó y ejecutó `bit.registrar("retroceder", estado)` en la línea 25 para devolver la pila a 0 | Lo verifiqué corriendo `python semana2/trazar.py bodega 1 g2` y viendo la sangría de la pila volver a 0 después del evento 8 |
Aunque la verdad fue un poco de confuso entenderlo por lo que usa lineas de codigo pero a la final como es un simple agente que hara lo mismo siempre entonces se puede predecir facil, en este caso ya sabia que si acabo las opciones de dicha rama, los posibles empujes, no tendria mas opciones que regresar a su pila 0 que es como el piso cero de las decisiones tomadas hasta el momento

| Que me ayudara a formular una regla de poda para evitar estados sin salida en *La bodega* | Que si al empujar una caja hacia una casilla que no es muelle esta queda contra dos paredes perpendiculares, nunca podrá sacarse y debe podarse | Lo comprobé en `equipo/g3_bodega.py` corriendo `python semana3/probar_regla.py bodega`, donde la regla tuvo veredicto `bien` y evitó 135 tropiezos en el nivel 3 |
En este caso fue util el pedirle ayuda por que asi ya dio una regla para que en el futuro ahorrar "tropiezos" y como en este caso de la bodega use 2 reglas, las dos fueron indispensables y en el momento de podar ahorrar demasiados pasos, por asi decirlo dio un pensamiento de lo que es malo y se evita para futuros movimientos y economizando movimientos

| Que me explicara cómo comprobar si los 10 audios del narrador tenían los nombres y ubicaciones correctas | Que cada archivo debía llamarse `g{capitulo}_e{evento:03d}.mp3` dentro de `equipo/voces/` según `guion.txt` | Lo verifiqué corriendo `python semana4/revisar_guion.py bodega`, que confirmó `10 de 10 lineas tienen audio` |
En elevenLabs meti el dialogo de cada audio, en este caso cada uno tenia su respectivo parrafo a decir y que apareceria durante dicho estado especifico en el que el narrador le habla a pixie.
Luego de entrar todos los audios verifique que se dijera lo propuesto en el parrafo y que no se saltara ninguno para cada estado correspondiente

| Que me indicara cómo ensamblar la película final con sonido y comprobar que todas las frases sonaran | Que al ejecutar `python equipo/correr.py` los audios se incrustan dentro de `equipo/bodega_sala_nivel2.html` sin depender de internet ni de la carpeta `voces/` | Lo comprobé viendo la salida `Narrador: 10 lineas, 10 con voz` y abriendo `equipo/bodega_sala_nivel2.html` con doble clic en el navegador |
Como dije anteriormente solo fue poner los audios que me diera luz verde por asi decirlo de que ya no FALTA audios con sonido y ya solo faltaba entrar a la pelicula y que dijera en cada parte lo que era.