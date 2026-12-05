"""Heurísticas del 8-Puzzle."""

# Distribución final que debe alcanzar el tablero; el 0 representa el espacio vacío.
OBJETIVO = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def manhattan(estado):
    """Suma la distancia horizontal y vertical de cada ficha hasta su destino."""
    total = 0

    for posicion, ficha in enumerate(estado):
        # El espacio vacío no se cuenta como una ficha.
        if ficha == 0:
            continue

        # Busca dónde debe estar la ficha en el tablero objetivo.
        destino = OBJETIVO.index(ficha)

        # Convierte las posiciones lineales en fila y columna.
        fila, columna = divmod(posicion, 3)
        fila_obj, col_obj = divmod(destino, 3)

        # Suma los pasos horizontales y verticales que le faltan a esta ficha.
        total += abs(fila - fila_obj) + abs(columna - col_obj)

    return total


def mal_colocadas(estado):
    """Cuenta las fichas que no están en su posición final, sin contar el 0."""
    return sum(
        ficha != 0 and ficha != OBJETIVO[i]
        for i, ficha in enumerate(estado)
    )


def es_resoluble(estado):
    """Indica si el tablero puede llegar al objetivo.

    En el 8-Puzzle, la mitad de las permutaciones no tiene solución: solo son
    resolubles las que tienen un número par de inversiones (ignorando el 0).
    """
    fichas = [ficha for ficha in estado if ficha != 0]
    inversiones = sum(
        1
        for i in range(len(fichas))
        for j in range(i + 1, len(fichas))
        if fichas[i] > fichas[j]
    )
    return inversiones % 2 == 0
