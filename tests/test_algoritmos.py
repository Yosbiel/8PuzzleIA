import sys
import unittest
from pathlib import Path

# Permite importar los módulos del backend al ejecutar las pruebas desde tests/.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))
from algoritmos import a_estrella, ida_estrella, reconstruir, vecinos
from heuristicas import OBJETIVO, manhattan, mal_colocadas

ALGORITMOS = (a_estrella, ida_estrella)
HEURISTICAS = (manhattan, mal_colocadas)


def aplicar_movimientos(estado, movimientos):
    """Aplica una lista de movimientos (arriba, abajo, izquierda, derecha) al tablero."""
    desplazamientos = {"arriba": -3, "abajo": 3, "izquierda": -1, "derecha": 1}
    tablero = list(estado)
    for movimiento in movimientos:
        i = tablero.index(0)
        j = i + desplazamientos[movimiento]
        tablero[i], tablero[j] = tablero[j], tablero[i]
    return tuple(tablero)


class PruebasHeuristicas(unittest.TestCase):
    def test_heuristicas_en_objetivo_son_cero(self):
        self.assertEqual(manhattan(OBJETIVO), 0)
        self.assertEqual(mal_colocadas(OBJETIVO), 0)

    def test_manhattan_una_ficha_desplazada(self):
        # La ficha 8 está una columna a la derecha de su destino: un solo paso.
        estado = (1, 2, 3, 4, 5, 6, 7, 0, 8)
        self.assertEqual(manhattan(estado), 1)
        self.assertEqual(mal_colocadas(estado), 1)

    def test_mal_colocadas_no_cuenta_el_vacio(self):
        # Solo las fichas 1 y 2 están cambiadas; el 0 no se cuenta.
        estado = (2, 1, 3, 4, 5, 6, 7, 8, 0)
        self.assertEqual(mal_colocadas(estado), 2)
        self.assertEqual(manhattan(estado), 2)

    def test_manhattan_suma_distancias_y_no_solo_cuenta(self):
        # Dos fichas intercambiadas en diagonal: cada una cuenta como mal colocada,
        # pero Manhattan suma la distancia recorrida por ambas.
        estado = (8, 2, 3, 4, 5, 6, 7, 1, 0)
        self.assertEqual(mal_colocadas(estado), 2)
        self.assertEqual(manhattan(estado), 6)


class PruebasVecinos(unittest.TestCase):
    def test_esquina_tiene_dos_movimientos(self):
        # El 0 está en la esquina superior izquierda: solo puede moverse a la derecha o abajo.
        movimientos = {m for m, _ in vecinos((0, 1, 2, 3, 4, 5, 6, 7, 8))}
        self.assertEqual(movimientos, {"derecha", "abajo"})

    def test_centro_tiene_cuatro_movimientos(self):
        movimientos = {m for m, _ in vecinos((1, 2, 3, 4, 0, 5, 6, 7, 8))}
        self.assertEqual(movimientos, {"arriba", "abajo", "izquierda", "derecha"})

    def test_vecinos_no_modifican_el_estado_original(self):
        estado = (1, 2, 3, 4, 0, 5, 6, 7, 8)
        vecinos(estado)
        self.assertEqual(estado, (1, 2, 3, 4, 0, 5, 6, 7, 8))


class PruebasReconstruir(unittest.TestCase):
    def test_reconstruir_camino_simple(self):
        inicial = (1, 2, 3, 4, 5, 6, 7, 0, 8)
        padres = {
            (1, 2, 3, 4, 5, 6, 7, 8, 0): ((1, 2, 3, 4, 5, 6, 7, 0, 8), "derecha"),
        }
        self.assertEqual(reconstruir(padres, (1, 2, 3, 4, 5, 6, 7, 8, 0)), ["derecha"])
        self.assertEqual(reconstruir({}, inicial), [])


class PruebasAlgoritmos(unittest.TestCase):
    def test_tablero_resuelto_no_necesita_movimientos(self):
        for algoritmo in ALGORITMOS:
            for heuristica in HEURISTICAS:
                movimientos, expandidos = algoritmo(OBJETIVO, heuristica)
                self.assertEqual(movimientos, [])
                self.assertEqual(expandidos, 0)

    def test_un_movimiento(self):
        estado = (1, 2, 3, 4, 5, 6, 7, 0, 8)
        for algoritmo in ALGORITMOS:
            for heuristica in HEURISTICAS:
                movimientos, _ = algoritmo(estado, heuristica)
                self.assertEqual(len(movimientos), 1)
                self.assertEqual(aplicar_movimientos(estado, movimientos), OBJETIVO)

    def test_solucion_aplica_hasta_el_objetivo(self):
        # Tablero de la instancia N5_1 del experimento (5 movimientos desde el objetivo).
        estado = (2, 0, 3, 1, 4, 5, 7, 8, 6)
        for algoritmo in ALGORITMOS:
            for heuristica in HEURISTICAS:
                movimientos, _ = algoritmo(estado, heuristica)
                self.assertEqual(aplicar_movimientos(estado, movimientos), OBJETIVO)

    def test_ambos_algoritmos_encuentran_la_misma_longitud_optima(self):
        # Con heurísticas admisibles, A* e IDA* deben dar soluciones de igual longitud.
        estados = [
            (2, 0, 3, 1, 4, 5, 7, 8, 6),
            (1, 5, 2, 0, 4, 3, 7, 8, 6),
            (1, 2, 3, 7, 6, 0, 5, 4, 8),
        ]
        for estado in estados:
            longitudes = set()
            for algoritmo in ALGORITMOS:
                for heuristica in HEURISTICAS:
                    movimientos, _ = algoritmo(estado, heuristica)
                    longitudes.add(len(movimientos))
            self.assertEqual(len(longitudes), 1, f"Longitudes distintas para {estado}")


if __name__ == "__main__":
    unittest.main()
