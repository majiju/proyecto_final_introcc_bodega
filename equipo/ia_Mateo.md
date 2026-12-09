# Bitácora individual - Semana 2
**Integrante:** Mateo
**Mundo:** La bodega (nivel 1)

## Ejercicio de predicción (Paso 3)
* **Números probados:** 3, 8 y 11.
* **Predicción fallida (Evento 8 al 9):** Al detenerme en el evento 8 (`tropieza: una caja quedó arrinconada fuera del muelle`, en pila 1), predije que el evento 9 sería un `avanza` (línea 23) o un nuevo `tropieza` (línea 27) probando otro empuje desde ese mismo nivel.
* **Qué ocurrió realmente:** El evento 9 fue un `retrocede` producido por la **línea 25** de `g2_con_hilo.py`, devolviendo la pila a 0.
* **Por qué fallé:** En el estado del evento 8 ya se habían probado todas las opciones disponibles dentro del ciclo `for` de la línea 19 para esa rama. Al terminar el ciclo sin más opciones pendientes, la llamada recursiva finalizó y ejecutó `bit.registrar("retroceder", estado)` en la línea 25 para volver a la raíz antes de probar el empuje de la caja en fila 4, columna 3 hacia el este (evento 11).

## Regla de poda propuesta (Tarea 3)
Si al empujar una caja hacia una casilla que no es un muelle esta queda contra dos paredes formando esquina, entonces ese movimiento se descarta sin explorar más por esa rama.

---

# Bitácora individual - Semana 3
**Integrante:** Mateo
**Mundo:** La bodega (nivel 2)

## Análisis de una poda en la película (Tarea 2)
* **Regla que produjo la poda:** `Regla 1: la caja queda arrinconada fuera de un muelle.`
* **Qué intentó hacer el agente:** Pixie evaluó empujar una caja hacia una casilla pegada a dos paredes perpendiculares (una esquina) donde no hay ningún muelle de destino.
* **Por qué esa decisión no llevaba a ninguna solución:** En *La bodega* las cajas solo se pueden empujar (no se halan ni se pueden rodear cuando quedan contra dos muros). Si una caja cae en esa esquina, queda completamente bloqueada para el resto de la partida y nunca podrá llegar a su muelle, por lo que explorar esa rama solo generaría tropiezos innecesarios.

---

# Resumen de uso de IA (Entrega Final)

| Qué le pedí | Qué me respondió | Cómo comprobé que era correcto |
|---|---|---|
| Que me explicara por qué en `g2_con_hilo.py` el evento 9 fue un `retrocede` en lugar de otro `avanza` | Que al agotarse las opciones del ciclo `for` (línea 19) en el evento 8, la recursión terminó y ejecutó `bit.registrar("retroceder", estado)` en la línea 25 para devolver la pila a 0 | Lo verifiqué corriendo `python semana2/trazar.py bodega 1 g2` y viendo la sangría de la pila volver a 0 después del evento 8 |
| Que me ayudara a formular una regla de poda para evitar estados sin salida en *La bodega* | Que si al empujar una caja hacia una casilla que no es muelle esta queda contra dos paredes perpendiculares, nunca podrá sacarse y debe podarse | Lo comprobé en `equipo/g3_bodega.py` corriendo `python semana3/probar_regla.py bodega`, donde la regla tuvo veredicto `bien` y evitó 135 tropiezos en el nivel 3 |
| Que me explicara cómo comprobar si los 10 audios del narrador tenían los nombres y ubicaciones correctas | Que cada archivo debía llamarse `g{capitulo}_e{evento:03d}.mp3` dentro de `equipo/voces/` según `guion.txt` | Lo verifiqué corriendo `python semana4/revisar_guion.py bodega`, que confirmó `10 de 10 lineas tienen audio` |
| Que me indicara cómo ensamblar la película final con sonido y comprobar que todas las frases sonaran | Que al ejecutar `python equipo/correr.py` los audios se incrustan dentro de `equipo/bodega_sala_nivel2.html` sin depender de internet ni de la carpeta `voces/` | Lo comprobé viendo la salida `Narrador: 10 lineas, 10 con voz` y abriendo `equipo/bodega_sala_nivel2.html` con doble clic en el navegador |
| Que me explicara cómo resolver el error de Git `untracked working tree files would be overwritten by merge` al sincronizar con mi compañera | Que existían archivos HTML generados localmente fuera de `equipo/` que chocaban con los del repositorio remoto y debían limpiarse antes de hacer `git pull` | Lo verifiqué ejecutando `git status` y completando la fusión con `git pull origin main` sin conflictos |