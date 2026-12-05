import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))
from app import app  # noqa: E402

RESOLVIDO = [1, 2, 3, 4, 5, 6, 7, 8, 0]


class PruebasApi(unittest.TestCase):
    def setUp(self):
        self.cliente = app.test_client()

    def resolver(self, estado, algoritmo="A*", heuristica="manhattan"):
        return self.cliente.post("/api/resolver", json={
            "estado": estado, "algoritmo": algoritmo, "heuristica": heuristica,
        })

    def test_pagina_principal_carga(self):
        respuesta = self.cliente.get("/")
        self.assertEqual(respuesta.status_code, 200)
        self.assertIn(b"heuristicSelect", respuesta.data)

    def test_resolver_incluye_estados_en_memoria(self):
        respuesta = self.resolver([2, 0, 3, 1, 4, 5, 7, 8, 6])
        datos = respuesta.get_json()
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(datos["cantidad_movimientos"], 5)
        self.assertEqual(datos["estados_pico"], 12)

    def test_ida_estrella_usa_menos_estados_en_memoria(self):
        a = self.resolver([2, 0, 3, 1, 4, 5, 7, 8, 6], "A*").get_json()
        ida = self.resolver([2, 0, 3, 1, 4, 5, 7, 8, 6], "IDA*").get_json()
        self.assertLess(ida["estados_pico"], a["estados_pico"])

    def test_tablero_resuelto_tiene_cero_movimientos(self):
        datos = self.resolver(RESOLVIDO).get_json()
        self.assertEqual(datos["cantidad_movimientos"], 0)
        self.assertEqual(datos["estados_pico"], 0)

    def test_tablero_no_resoluble_responde_422(self):
        respuesta = self.resolver([2, 1, 3, 4, 5, 6, 7, 8, 0])
        self.assertEqual(respuesta.status_code, 422)

    def test_tablero_invalido_responde_400(self):
        respuesta = self.resolver([1, 1, 3, 4, 5, 6, 7, 8, 0])
        self.assertEqual(respuesta.status_code, 400)

    def test_resultados_del_experimento(self):
        respuesta = self.cliente.get("/api/resultados")
        self.assertEqual(respuesta.status_code, 200)
        datos = respuesta.get_json()
        self.assertEqual(len(datos["resumen"]), 4)
        self.assertEqual(len(datos["instancias"]), 60)
        self.assertEqual({r["alg"] for r in datos["resumen"]}, {"A*", "IDA*"})


if __name__ == "__main__":
    unittest.main()
