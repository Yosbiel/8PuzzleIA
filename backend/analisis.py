"""Resume los resultados agrupados por algoritmo y heurística."""
import csv
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
ORIGEN = RAIZ / "resultados" / "resultados_experimentales.csv"
DESTINO = RAIZ / "resultados" / "resumen_experimental.csv"


def analizar():
    if not ORIGEN.exists():
        raise SystemExit("No existe resultados_experimentales.csv. Ejecuta los experimentos primero.")

    grupos = defaultdict(list)
    with ORIGEN.open(newline="", encoding="utf-8") as archivo:
        for fila in csv.DictReader(archivo):
            grupos[(fila["algoritmo"], fila["heuristica"])].append(fila)

    campos = (
        "algoritmo", "heuristica", "casos", "resueltos",
        "tiempo_promedio", "expansiones_promedio", "movimientos_promedio",
        "memoria_pico_promedio_kib"
    )
    with DESTINO.open("w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=campos)
        escritor.writeheader()
        for (algoritmo, heuristica), filas in sorted(grupos.items()):
            exitos = [f for f in filas if f["estado"] == "resuelto"]
            promedio = lambda campo: (
                f"{sum(float(f[campo]) for f in exitos) / len(exitos):.8f}"
                if exitos else ""
            )
            escritor.writerow({
                "algoritmo": algoritmo,
                "heuristica": heuristica,
                "casos": len(filas),
                "resueltos": len(exitos),
                "tiempo_promedio": promedio("tiempo_segundos"),
                "expansiones_promedio": promedio("expandidos"),
                "movimientos_promedio": promedio("movimientos"),
                "memoria_pico_promedio_kib": promedio("memoria_pico_kib"),
            })
    print(f"Resumen creado: {DESTINO}")


if __name__ == "__main__":
    analizar()
