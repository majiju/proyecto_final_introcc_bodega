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