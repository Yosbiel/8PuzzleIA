import sys
import unittest
from pathlib import Path

# Permite importar los módulos del backend al ejecutar las pruebas desde tests/.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))
from algoritmos import a_estrella, ida_estrella
from heuristicas import manhattan, mal_colocadas


class Pruebas(unittest.TestCase):
    def test_heuristicas_objetivo(self):
        # En el tablero objetivo, ambas heurísticas deben estimar cero pasos.
        objetivo = (1, 2, 3, 4, 5, 6, 7, 8, 0)
        self.assertEqual(manhattan(objetivo), 0)
        self.assertEqual(mal_colocadas(objetivo), 0)

    def test_algoritmos(self):
        # Este tablero se resuelve moviendo una sola vez la ficha 8.
        estado = (1, 2, 3, 4, 5, 6, 7, 0, 8)

        # Comprueba A* e IDA* con las dos heurísticas disponibles.
        for algoritmo in (a_estrella, ida_estrella):
            for heuristica in (manhattan, mal_colocadas):
                movimientos, _ = algoritmo(estado, heuristica)
                self.assertEqual(len(movimientos), 1)


if __name__ == "__main__":
    unittest.main()
