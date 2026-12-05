"""Servidor web del juego 8-Puzzle."""
import sys
import time
from pathlib import Path

import csv

from flask import Flask, jsonify, render_template, request

if getattr(sys, "frozen", False):
    RAIZ = Path(sys._MEIPASS)
else:
    RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from algoritmos import a_estrella, ida_estrella
from heuristicas import es_resoluble, manhattan, mal_colocadas

app = Flask(
    __name__,
    template_folder=str(RAIZ / "templates"),
    static_folder=None,
)


@app.get("/")
def inicio():
    return render_template("index.html")


@app.post("/api/resolver")
def resolver():
    datos = request.get_json(silent=True) or {}
    try:
        estado = tuple(int(x) for x in datos["estado"])
        if len(estado) != 9 or sorted(estado) != list(range(9)):
            raise ValueError
    except (KeyError, TypeError, ValueError):
        return jsonify({"error": "El tablero debe contener los números del 0 al 8."}), 400

    if not es_resoluble(estado):
        return jsonify({"error": "Este tablero no tiene solución."}), 422

    nombre_algoritmo = datos.get("algoritmo", "A*")
    nombre_heuristica = datos.get("heuristica", "manhattan")
    funciones = {"A*": a_estrella, "IDA*": ida_estrella}
    heuristicas = {"manhattan": manhattan, "mal_colocadas": mal_colocadas}
    if nombre_algoritmo not in funciones or nombre_heuristica not in heuristicas:
        return jsonify({"error": "Algoritmo o heurística no válidos."}), 400

    inicio = time.perf_counter()
    estadisticas = {}
    movimientos, expandidos = funciones[nombre_algoritmo](
        estado, heuristicas[nombre_heuristica], estadisticas
    )
    duracion = time.perf_counter() - inicio
    if movimientos is None:
        return jsonify({"error": "No se encontró solución."}), 422
    return jsonify({
        "movimientos": movimientos,
        "cantidad_movimientos": len(movimientos),
        "expandidos": expandidos,
        "estados_pico": estadisticas.get("estados_pico", 0),
        "tiempo_segundos": round(duracion, 8),
    })


def _leer_csv(ruta):
    with open(ruta, encoding="utf-8", newline="") as archivo:
        return list(csv.DictReader(archivo))


@app.get("/api/resultados")
def resultados():
    """Datos guardados del experimento, para la pestaña Experimento."""
    carpeta = RAIZ / "resultados"
    try:
        resumen = _leer_csv(carpeta / "resumen_experimental.csv")
        instancias = _leer_csv(carpeta / "resultados_experimentales.csv")
    except FileNotFoundError:
        return jsonify({"error": "No se encontraron los resultados del experimento."}), 404

    return jsonify({
        "resumen": [{
            "alg": r["algoritmo"], "heu": r["heuristica"],
            "tiempo": float(r["tiempo_promedio"]), "nodos": float(r["expansiones_promedio"]),
            "mov": float(r["movimientos_promedio"]), "mem": float(r["memoria_pico_promedio_kib"]),
        } for r in resumen],
        "instancias": [{
            "id": r["id"], "nivel": int(r["nivel"]), "alg": r["algoritmo"], "heu": r["heuristica"],
            "mov": int(r["movimientos"]), "nodos": int(r["expandidos"]),
            "tiempo": float(r["tiempo_segundos"]), "mem": float(r["memoria_pico_kib"]),
        } for r in instancias],
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
