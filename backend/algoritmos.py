"""Implementaciones de A* e IDA* para el 8-Puzzle."""
import heapq
from itertools import count


def vecinos(estado):
    """Devuelve los movimientos legales desde un estado."""
    i = estado.index(0)
    fila, columna = divmod(i, 3)
    opciones = []
    for nombre, desplazamiento, permitido in (
        ("arriba", -3, fila > 0),
        ("abajo", 3, fila < 2),
        ("izquierda", -1, columna > 0),
        ("derecha", 1, columna < 2),
    ):
        if permitido:
            nuevo = list(estado)
            j = i + desplazamiento
            nuevo[i], nuevo[j] = nuevo[j], nuevo[i]
            opciones.append((nombre, tuple(nuevo)))
    return opciones


def reconstruir(padres, estado):
    camino = []
    while estado in padres:
        anterior, movimiento = padres[estado]
        camino.append(movimiento)
        estado = anterior
    return camino[::-1]


def a_estrella(inicial, heuristica):
    """Resuelve el tablero con A*."""
    objetivo = (1, 2, 3, 4, 5, 6, 7, 8, 0)
    if inicial == objetivo:
        return [], 0
    serie = count()
    frontera = [(heuristica(inicial), 0, next(serie), inicial)]
    costos = {inicial: 0}
    padres = {}
    expandidos = 0

    while frontera:
        _, costo, _, actual = heapq.heappop(frontera)
        if costo != costos.get(actual):
            continue
        if actual == objetivo:
            return reconstruir(padres, actual), expandidos
        expandidos += 1
        for movimiento, siguiente in vecinos(actual):
            nuevo_costo = costo + 1
            if nuevo_costo < costos.get(siguiente, float("inf")):
                costos[siguiente] = nuevo_costo
                padres[siguiente] = (actual, movimiento)
                prioridad = nuevo_costo + heuristica(siguiente)
                heapq.heappush(
                    frontera,
                    (prioridad, nuevo_costo, next(serie), siguiente)
                )
    return None, expandidos


def ida_estrella(inicial, heuristica):
    """Resuelve el tablero con IDA*."""
    objetivo = (1, 2, 3, 4, 5, 6, 7, 8, 0)
    if inicial == objetivo:
        return [], 0

    limite = heuristica(inicial)
    expandidos = 0
    camino = []
    visitados = set()

    def buscar(actual, costo, limite_actual, anterior):
        nonlocal expandidos
        estimado = costo + heuristica(actual)
        if estimado > limite_actual:
            return estimado
        if actual == objetivo:
            return True

        menor_limite = float("inf")
        expandidos += 1
        for movimiento, siguiente in vecinos(actual):
            if siguiente == anterior or siguiente in visitados:
                continue
            visitados.add(siguiente)
            camino.append(movimiento)
            resultado = buscar(siguiente, costo + 1, limite_actual, actual)
            if resultado is True:
                return True
            menor_limite = min(menor_limite, resultado)
            camino.pop()
            visitados.remove(siguiente)
        return menor_limite

    while True:
        visitados.clear()
        visitados.add(inicial)
        resultado = buscar(inicial, 0, limite, None)
        if resultado is True:
            return camino.copy(), expandidos
        if resultado == float("inf"):
            return None, expandidos
        limite = resultado
