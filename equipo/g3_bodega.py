# g3_bodega.py  ---  generacion 3 del equipo
#
# Es la generacion 2 con dos reglas que podan antes de empujar:
#   Regla 1. Si la caja queda en una esquina que no es muelle, entonces esa decision no lleva a ninguna solucion.
#   Regla 2. Si los empujes minimos que faltan son mas que los que quedaran, entonces esa decision no lleva a ninguna solucion.


# ----------------------------------------------------------------- las reglas
# Cada regla recibe el estado y una decision que TODAVIA NO se ha tomado.
# Devuelve True solo si puede asegurar que esa decision no lleva a ninguna
# solucion. Si no esta segura, devuelve False: en la duda, no se poda.
# La primera linea del docstring es la frase que sale en la pelicula.


def regla_1(mundo, caso, estado, decision):
    """Regla 1: la caja queda arrinconada fuera de un muelle."""
    caja, lado = decision
    destino = mundo.mover(caja, lado)
    return mundo.arrinconada(caso, destino)


def regla_2(mundo, caso, estado, decision):
    """Regla 2: no alcanzan los empujes para llevar las cajas a los muelles."""
    caja_movida, lado = decision
    destino = mundo.mover(caja_movida, lado)
    cajas_nuevas = [destino if c == caja_movida else c for c in estado["cajas"]]
    falta = sum(min(mundo.distancia(c, m) for m in caso["metas"]) for c in cajas_nuevas)
    return falta > mundo.quedan(caso, estado) - 1


REGLAS = [regla_1, regla_2]


def descartada(mundo, caso, estado, decision):
    """El texto de la primera regla que descarta la decision, o "" si ninguna la descarta."""
    for regla in REGLAS:
        if regla(mundo, caso, estado, decision):
            return regla.__doc__.strip().split("\n")[0]
    return ""


# ----------------------------------------------------------------- la busqueda (la de la generacion 2, con las reglas)
def resolver(mundo, caso, bit):
    """Busca todas las soluciones del caso. Devuelve cuantas hallo."""
    return buscar(mundo, caso, mundo.inicio(caso), bit)


def buscar(mundo, caso, estado, bit):
    if mundo.completo(caso, estado):                       # caso base: todo decidido y nada roto
        bit.registrar("solucion", estado, mundo.respuesta(caso, estado))
        return 1
    total = 0
    for decision in mundo.opciones(caso, estado):
        regla = descartada(mundo, caso, estado, decision)
        if regla != "":                                    # una regla asegura que por ahi no hay solucion
            bit.registrar("podar", estado, regla)
            continue
        nuevo = mundo.aplicar(caso, estado, decision)
        falla = mundo.viola(caso, nuevo)
        if falla == "":
            bit.registrar("avanzar", nuevo, mundo.decir(caso, decision))
            total = total + buscar(mundo, caso, nuevo, bit)
            bit.registrar("retroceder", estado)            # el hilo: volver a donde estaba
        else:
            bit.registrar("rechazar", nuevo, falla)
    return total
