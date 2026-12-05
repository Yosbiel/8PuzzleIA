"""Implementaciones de A* e IDA* para el 8-Puzzle."""
import heapq
from itertools import count


def _registrar(estadisticas, pico):
    """Guarda el máximo de estados en memoria a la vez, si el llamador lo pidió."""
    if estadisticas is not None:
        estadisticas["estados_pico"] = pico


def vecinos(estado):
    """Devuelve los movimientos legales desde un estado."""
    # La ficha vacía (0) es la que se desplaza para generar los vecinos.
    i = estado.index(0)
    fila, columna = divmod(i, 3)
    opciones = []

    # Cada desplazamiento se permite solo si no sale de los límites del tablero.
    for nombre, desplazamiento, permitido in (
        ("arriba", -3, fila > 0),
        ("abajo", 3, fila < 2),
        ("izquierda", -1, columna > 0),
        ("derecha", 1, columna < 2),
    ):
        if permitido:
            # Se crea una copia para no modificar el estado original.
            nuevo = list(estado)
            j = i + desplazamiento
            nuevo[i], nuevo[j] = nuevo[j], nuevo[i]
            opciones.append((nombre, tuple(nuevo)))

    return opciones


def reconstruir(padres, estado):
    # Se retrocede desde el estado final siguiendo los estados anteriores.
    camino = []
    while estado in padres:
        anterior, movimiento = padres[estado]
        camino.append(movimiento)
        estado = anterior

    # Los movimientos se guardaron desde el final; se invierte el orden.
    return camino[::-1]


def a_estrella(inicial, heuristica, estadisticas=None):
    """Resuelve el tablero con A*."""
    objetivo = (1, 2, 3, 4, 5, 6, 7, 8, 0)

    # Si el tablero ya está resuelto, no hace falta buscar movimientos.
    if inicial == objetivo:
        _registrar(estadisticas, 0)
        return [], 0

    # La cola prioriza el menor valor f(n) = g(n) + h(n).
    # El contador evita comparar estados cuando dos prioridades son iguales.
    serie = count()
    frontera = [(heuristica(inicial), 0, next(serie), inicial)]

    # Guarda el menor costo conocido para llegar a cada estado.
    costos = {inicial: 0}

    # Registra de qué estado venimos y qué movimiento se hizo.
    padres = {}
    expandidos = 0
    pico = 1

    while frontera:
        pico = max(pico, len(costos))
        # Se extrae de la frontera el estado con menor prioridad.
        _, costo, _, actual = heapq.heappop(frontera)

        # Descarta entradas antiguas si ya se encontró un camino más barato.
        if costo != costos.get(actual):
            continue

        # Al llegar al objetivo, se reconstruye la secuencia de movimientos.
        if actual == objetivo:
            _registrar(estadisticas, pico)
            return reconstruir(padres, actual), expandidos

        # Expandir un estado significa generar y evaluar sus vecinos.
        expandidos += 1
        for movimiento, siguiente in vecinos(actual):
            nuevo_costo = costo + 1

            # Solo se conserva el vecino si se encontró un camino más económico.
            if nuevo_costo < costos.get(siguiente, float("inf")):
                costos[siguiente] = nuevo_costo
                padres[siguiente] = (actual, movimiento)

                # A* combina el costo recorrido con la estimación heurística.
                prioridad = nuevo_costo + heuristica(siguiente)
                heapq.heappush(
                    frontera,
                    (prioridad, nuevo_costo, next(serie), siguiente)
                )

    # La frontera vacía indica que no se encontró una solución.
    _registrar(estadisticas, pico)
    return None, expandidos


def ida_estrella(inicial, heuristica, estadisticas=None):
    """Resuelve el tablero con IDA*."""
    objetivo = (1, 2, 3, 4, 5, 6, 7, 8, 0)

    # Comprueba primero si el tablero ya está resuelto.
    if inicial == objetivo:
        _registrar(estadisticas, 0)
        return [], 0

    # El primer umbral comienza con la estimación heurística del estado inicial.
    limite = heuristica(inicial)
    expandidos = 0
    pico = 1

    # Almacena la ruta actual durante la búsqueda en profundidad.
    camino = []

    # Evita volver a visitar estados que ya están en la ruta actual.
    visitados = set()

    def buscar(actual, costo, limite_actual, anterior):
        nonlocal expandidos, pico

        # f(n) suma el costo acumulado y la estimación hasta el objetivo.
        estimado = costo + heuristica(actual)

        # Si se supera el umbral, se poda esta rama y se devuelve su estimación.
        if estimado > limite_actual:
            return estimado

        # Se encontró el objetivo: la ruta actual contiene la solución.
        if actual == objetivo:
            return True

        # Guarda el menor valor que superó el límite para la siguiente iteración.
        menor_limite = float("inf")
        expandidos += 1

        for movimiento, siguiente in vecinos(actual):
            # Evita deshacer el último movimiento o repetir un estado de la ruta.
            if siguiente == anterior or siguiente in visitados:
                continue

            # Añade el vecino a la ruta y continúa la búsqueda en profundidad.
            visitados.add(siguiente)
            pico = max(pico, len(visitados))
            camino.append(movimiento)
            resultado = buscar(siguiente, costo + 1, limite_actual, actual)

            # Si se encontró la solución, se propaga el resultado sin deshacer la ruta.
            if resultado is True:
                return True

            # Si no se encontró, se registra el siguiente límite necesario.
            menor_limite = min(menor_limite, resultado)

            # Se retira el último paso para probar otra rama.
            camino.pop()
            visitados.remove(siguiente)

        return menor_limite

    while True:
        # Cada iteración comienza con el umbral calculado en la anterior.
        visitados.clear()
        visitados.add(inicial)
        resultado = buscar(inicial, 0, limite, None)

        if resultado is True:
            _registrar(estadisticas, pico)
            return camino.copy(), expandidos

        # Si ninguna rama propone un límite mayor, no hay solución alcanzable.
        if resultado == float("inf"):
            _registrar(estadisticas, pico)
            return None, expandidos

        # IDA* aumenta el umbral al menor costo que excedió el límite anterior.
        limite = resultado
