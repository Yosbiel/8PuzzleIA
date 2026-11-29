import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))
from algoritmos import a_estrella, ida_estrella
from heuristicas import manhattan, mal_colocadas

class Pruebas(unittest.TestCase):
    def test_heuristicas_objetivo(self):
        objetivo = (1, 2, 3, 4, 5, 6, 7, 8, 0)
        self.assertEqual(manhattan(objetivo), 0)
        self.assertEqual(mal_colocadas(objetivo), 0)

    def test_algoritmos(self):
        estado = (1, 2, 3, 4, 5, 6, 7, 0, 8)
        for algoritmo in (a_estrella, ida_estrella):
            for heuristica in (manhattan, mal_colocadas):
                movimientos, _ = algoritmo(estado, heuristica)
                self.assertEqual(len(movimientos), 1)

if __name__ == "__main__":
    unittest.main()
