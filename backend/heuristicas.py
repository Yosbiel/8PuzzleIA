"""Heurísticas del 8-Puzzle."""
OBJETIVO = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def manhattan(estado):
    total = 0
    for posicion, ficha in enumerate(estado):
        if ficha == 0:
            continue
        destino = OBJETIVO.index(ficha)
        fila, columna = divmod(posicion, 3)
        fila_obj, col_obj = divmod(destino, 3)
        total += abs(fila - fila_obj) + abs(columna - col_obj)
    return total


def mal_colocadas(estado):
    return sum(
        ficha != 0 and ficha != OBJETIVO[i]
        for i, ficha in enumerate(estado)
    )
