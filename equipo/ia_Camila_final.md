**Integrante:** Camila

**Mundo:** La bodega

**IA que usé:** Claude (de Anthropic), en la aplicación claude.ai.

## Cómo usé la IA (y qué hice yo)

* Le pedí que me explicara las guías y qué comandos correr. Los comandos los ejecuté en el computador y comparé lo que salía con lo que debía salir.
* Cuando algo falló, le mandé capturas de la terminal.
* En el ejercicio de predicción respondí antes de ver el resultado.
* La IA redactó el borrador de esta bitácora.

---

# Semana 2

## Ejercicio de predicción (paso 3)

* **Qué hice:** corrí la traza de la generación 2 en el nivel 1 hasta el evento 8 (`python3 semana2/trazar.py bodega 1 g2 8`) e intenté predecir el evento 9 antes de verlo.
* **Lo que predije:** que el agente iba a tropezar, y que eso lo producía la línea 25.
* **Qué ocurrió realmente:** el evento 9 es un `retrocede`, producido por la línea 25.
* **Por qué fallé:** no tuve en cuenta que en ese piso ya se habían probado todas las opciones (las de los eventos 2 y 8). Al terminarse el ciclo de la línea 19, el agente se devuelve. También mezclé el evento con la línea: los tropiezos salen de la línea 27 y los retrocesos de la 25.

---

# Semana 3

## Análisis de una poda (tarea)

* **Poda elegida:** nivel 2, generación 3, evento 2. La produjo la Regla 1: "la caja queda arrinconada fuera de un muelle".
* **Mi primera respuesta:** no entendía bien qué era podar; creía que ese empuje no servía porque llevaba a tropiezos.
* **Lo que entendí después:** podar es descartar una decisión antes de hacerla, porque se puede asegurar que por ahí no hay ninguna solución. Ese empuje dejaba la caja en una esquina que no es muelle. Como las cajas solo se empujan, ya no se podía sacar, y así nunca quedarían todas las cajas en los muelles.

---

# Semana 4

## Una explicación que fallé

* **La pregunta:** por qué el narrador dice cada frase en ese momento.
* **Lo que respondí:** que el narrador cuenta las consecuencias de que Pixie no tenga memoria.
* **Qué ocurre realmente:** las frases explican la diferencia en el momento de revisar las reglas. La generación 1 revisa al final, la 2 después de cada empuje y la 3 además antes de empujar. En el evento 2 de los tres capítulos se ve la misma esquina: la 1 sigue de largo, la 2 tropieza y la 3 poda.
* **Por qué fallé:** confundí "preguntar tarde" con "no recordar".

---

# Resumen de uso de IA

| Qué le pedí | Qué me respondió | Cómo comprobé que era correcto |
|---|---|---|
| Que me explicara paso a paso la guía de la semana 1 y dónde hacer cada cosa | Que se trabaja en la terminal, dentro de la carpeta del repositorio, empezando por probar el ejemplo de la cueva | Corrí `python3 correr.py` en `ejemplo_cueva` y salieron 486, 68 y 15 pasos, los mismos de la guía |
| Cómo conocer mi mundo | Que corriera `semana1/conocer.py bodega` | Salió "La bodega, nivel 1" con 4 opciones en el estado inicial |
| Cómo saber si ya existía la carpeta `equipo` | Que usara `dir equipo` y trajera los cambios del repositorio del equipo antes de crearla | Al principio no existía en mi copia; después de actualizar apareció con los archivos del equipo |
| Qué hacer con el error de `git pull` sobre un archivo sin seguimiento | Que borrara la película de prueba de la cueva, que se puede volver a generar, y repitiera el `git pull` | El `git pull` terminó y `dir equipo` mostró `g3_bodega.py`, `tabla.txt` y la película del nivel 2 |
| Una pista para predecir el evento 9 y la explicación de por qué fallé | Que contara las opciones ya probadas en ese piso: si no queda ninguna, el agente retrocede | Corrí `python3 semana2/trazar.py bodega 1 g2 9` y salió `retrocede` en la línea 25 |
| Que me explicara qué es una poda y por qué ese empuje no servía | Que es descartar la decisión sin hacerla, porque la caja quedaría en una esquina de la que no se puede sacar | Corrí `python3 semana3/probar_regla.py bodega` y las dos reglas salieron "bien": no descartaron ninguna solución en los niveles probados |
| Que revisara mi idea sobre lo que cuenta el narrador | Que no se trata de memoria, sino de cuándo revisa las reglas cada generación | Con `python3 semana4/revisar_guion.py bodega` comparé el evento 2 de los tres capítulos |
