import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))
from heuristicas import es_resoluble


class PruebasResoluble(unittest.TestCase):
    def test_objetivo_es_resoluble(self):
        self.assertTrue(es_resoluble((1, 2, 3, 4, 5, 6, 7, 8, 0)))

    def test_intercambio_de_dos_fichas_no_es_resoluble(self):
        # Un solo intercambio de dos fichas invierte la paridad: no tiene solución.
        self.assertFalse(es_resoluble((2, 1, 3, 4, 5, 6, 7, 8, 0)))

    def test_tablero_de_instancia_experimental_es_resoluble(self):
        self.assertTrue(es_resoluble((2, 0, 3, 1, 4, 5, 7, 8, 6)))

    def test_mitad_de_permutaciones_son_resolubles(self):
        from itertools import permutations
        total = list(permutations(range(9)))
        resolubles = sum(1 for p in total if es_resoluble(p))
        self.assertEqual(resolubles, len(total) // 2)


if __name__ == "__main__":
    unittest.main()
