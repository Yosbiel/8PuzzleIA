"""Genera 15 tableros y ejecuta las cuatro combinaciones experimentales."""
import csv
import random
import time
import tracemalloc
from pathlib import Path

from algoritmos import a_estrella, ida_estrella
from heuristicas import manhattan, mal_colocadas
from algoritmos import vecinos

RAIZ = Path(__file__).resolve().parents[1]
OBJETIVO = (1, 2, 3, 4, 5, 6, 7, 8, 0)
SEMILLA = 2026


def generar_instancias():
    random.seed(SEMILLA)
    vistos = {OBJETIVO}
    filas = []
    for nivel in (5, 10, 15, 20, 25):
        creadas = 0
        while creadas < 3:
            estado = OBJETIVO
            anterior = None
            for _ in range(nivel):
                opciones = [
                    nuevo for _, nuevo in vecinos(estado)
                    if nuevo != anterior
                ]
                anterior, estado = estado, random.choice(opciones)
            if estado in vistos:
                continue
            vistos.add(estado)
            creadas += 1
            filas.append({
                "id": f"N{nivel}_{creadas}",
                "nivel": nivel,
                "estado": ",".join(map(str, estado)),
            })
    destino = RAIZ / "resultados" / "instancias_8puzzle.csv"
    with destino.open("w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=("id", "nivel", "estado"))
        escritor.writeheader()
        escritor.writerows(filas)
    print(f"Instancias creadas: {len(filas)}")
    print(f"Semilla utilizada: {SEMILLA}")


def ejecutar():
    origen = RAIZ / "resultados" / "instancias_8puzzle.csv"
    destino = RAIZ / "resultados" / "resultados_experimentales.csv"
    if not origen.exists():
        generar_instancias()

    heuristicas = {
        "manhattan": manhattan,
        "mal_colocadas": mal_colocadas,
    }
    algoritmos = {"A*": a_estrella, "IDA*": ida_estrella}
    filas = []
    with origen.open(newline="", encoding="utf-8") as archivo:
        instancias = list(csv.DictReader(archivo))

    for instancia in instancias:
        estado = tuple(map(int, instancia["estado"].split(",")))
        for nombre_algoritmo, funcion in algoritmos.items():
            for nombre_heuristica, heuristica in heuristicas.items():
                # Primera pasada: tiempo y expansiones sin la sobrecarga del perfilador.
                inicio = time.perf_counter()
                movimientos, expandidos = funcion(estado, heuristica)
                duracion = time.perf_counter() - inicio

                # Segunda pasada: pico de memoria asignada por Python.
                # Se repite la misma búsqueda para no alterar la medición del tiempo.
                tracemalloc.start()
                try:
                    funcion(estado, heuristica)
                    _, pico_bytes = tracemalloc.get_traced_memory()
                finally:
                    tracemalloc.stop()
                memoria_pico_kib = pico_bytes / 1024

                filas.append({
                    "id": instancia["id"],
                    "nivel": instancia["nivel"],
                    "algoritmo": nombre_algoritmo,
                    "heuristica": nombre_heuristica,
                    "estado": "resuelto" if movimientos is not None else "sin_solucion",
                    "movimientos": len(movimientos) if movimientos is not None else "",
                    "expandidos": expandidos,
                    "tiempo_segundos": f"{duracion:.8f}",
                    "memoria_pico_kib": f"{memoria_pico_kib:.3f}",
                })

    campos = (
        "id", "nivel", "algoritmo", "heuristica", "estado",
        "movimientos", "expandidos", "tiempo_segundos", "memoria_pico_kib"
    )
    with destino.open("w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(filas)
    print(f"Resultados guardados: {len(filas)} registros")
    print(destino)


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "generar":
        generar_instancias()
    else:
        ejecutar()
