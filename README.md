<div align="center">

# 8PuzzleIA

### Estudio experimental de algoritmos de búsqueda informada

**Comparación de A\* e IDA\* mediante diferentes heurísticas en el problema del 8-Puzzle.**

---

Proyecto académico de Inteligencia Artificial

**Yosbiel Alejandro Díaz Cala**

</div>

---

## Descripción

8PuzzleIA es un proyecto académico para estudiar, implementar y evaluar algoritmos de búsqueda informada aplicados al 8-Puzzle.

La aplicación resuelve tableros con **A\*** o **IDA\***, permite elegir entre dos heurísticas y muestra la solución paso a paso. Se distribuye como ejecutable para Windows y también puede usarse desde el navegador del celular en la misma red Wi-Fi.

## Objetivos

- Implementar los algoritmos A\* e IDA\*.
- Evaluar diferentes heurísticas aplicadas al 8-Puzzle.
- Comparar el rendimiento de los algoritmos.
- Analizar el tiempo de ejecución, los nodos expandidos y la memoria utilizada.
- Realizar experimentos reproducibles.

## Algoritmos y heurísticas

| Algoritmo | Descripción |
|---|---|
| A\* | Búsqueda informada que combina el coste acumulado y la estimación heurística. |
| IDA\* | Búsqueda mediante profundización iterativa basada en umbrales de la función de evaluación. |

- **Distancia Manhattan:** suma de las distancias horizontales y verticales de cada ficha respecto a su posición objetivo.
- **Fichas mal colocadas:** número de fichas que no se encuentran en su posición objetivo, excluyendo el espacio vacío.

## Diseño experimental

El experimento usa 15 instancias distribuidas en cinco niveles de mezcla (5, 10, 15, 20 y 25 movimientos), tres por nivel. Cada instancia se resuelve con las cuatro combinaciones de algoritmo y heurística, lo que suma **60 ejecuciones**.

Las métricas evaluadas son el tiempo de ejecución, los nodos expandidos, la memoria pico y la longitud de la solución.

> La longitud de mezcla representa los movimientos aleatorios aplicados desde el estado objetivo y no necesariamente la distancia óptima del estado generado.

## Ejecutable de Windows

El ejecutable se genera automáticamente en GitHub Actions, por lo que no hace falta instalar Python ni Flask.

1. Abre la pestaña **Actions** del repositorio.
2. Selecciona **Compilar 8PuzzleIA para Windows** y abre la última ejecución completada.
3. Descarga el artefacto `8PuzzleIA-Windows`, extrae el ZIP y ejecuta `8PuzzleIA.exe`.

Al ejecutarlo, se abre el navegador en `http://127.0.0.1:5000`.

### Usar la aplicación desde el celular

1. Conecta la PC y el celular a la misma red Wi-Fi.
2. Ejecuta `8PuzzleIA.exe` en la PC.
3. En la ventana aparecerá la dirección para el celular, por ejemplo `http://192.168.1.105:5000`. Escríbela en Chrome.

La primera vez, Windows Defender Firewall pedirá permiso. Permite el acceso en **redes privadas**; si lo rechazas, el celular no podrá conectarse.

> La aplicación no tiene autenticación. Úsala solo en una red de confianza.

El cálculo ocurre en la PC, dentro del servidor de Python. Si cancelas, la interfaz deja de esperar, pero el servidor termina la búsqueda que ya empezó.

## Aplicación web

Puedes mezclar el tablero, armarlo tocando las fichas que están junto al hueco, o crear tu propio tablero con **Editar**. Si una ficha no puede moverse, se marca en rojo. Al armar el tablero en su orden, las fichas parpadean en verde.

Las acciones principales están debajo del tablero:

- **Mezclar** crea un tablero aleatorio.
- **Reiniciar** vuelve al tablero mezclado.
- **Editar** abre un tablero vacío para escribir tu propio tablero. Si no tiene solución, avisa antes de resolverlo.
- **Deshacer** retrocede el último movimiento manual (también con Ctrl+Z).
- **Pista** resalta la ficha que conviene mover según la solución óptima.

Con las flechas del teclado deslizas la ficha que está junto al hueco en esa dirección. Cuando armas un tablero, se guarda el menor número de movimientos que lo resolvió, como récord en este navegador.

Para resolver, los botones **Manhattan** y **Fichas mal colocadas** eligen la heurística. **Cancelar cálculo** detiene la espera mientras se resuelve, aunque el servidor de Python termina la búsqueda que ya empezó.

El panel ☰ abre primero los datos del experimento y tiene tres vistas:

- **Tableros:** ejemplos por nivel de dificultad. Cada nivel usa tableros cuya solución óptima tiene el número de movimientos indicado.
- **Experimento:** los datos guardados de las 15 instancias y las 60 ejecuciones.
- **En vivo:** las ejecuciones de la sesión, con promedios por combinación. Se conservan al recargar la página, en este mismo navegador, y puedes exportarlas a CSV.

En una PC, la columna En vivo está siempre a la derecha del tablero, desde 1200 px de ancho. En el teléfono, la barra de abajo permite cambiar entre las vistas. El botón de la luna y el sol cambia entre tema oscuro y claro, y el de la "i" explica los algoritmos.

La memoria en vivo es el número de estados guardados en el momento de mayor consumo. Es un conteo, no bytes, así que no se compara directamente con los KiB del experimento.

## Organización del proyecto

| Directorio | Contenido |
|---|---|
| `1_Informe/` | Informe académico en PDF y DOCX. |
| `2_Presentacion/` | Presentación académica. |
| `3_Propuesta/` | Propuesta del proyecto. |
| `backend/` | Algoritmos, heurísticas, servidor Flask, experimentos y análisis. |
| `templates/` | Interfaz web. |
| `resultados/` | Instancias y resultados experimentales en CSV. |
| `tests/` | Pruebas automatizadas. |
| `documentacion_tecnica/` | Notas de organización del proyecto. |
| `.github/workflows/` | Compilación del ejecutable de Windows. |
| `iniciar.py` | Punto de entrada del ejecutable. |
| `requirements.txt` | Dependencias de ejecución. |
| `requirements-build.txt` | Dependencias para compilar el ejecutable. |

## Pruebas y experimentos

Las pruebas cubren los algoritmos, las heurísticas, la resolubilidad de los tableros y la API. Para ejecutarlas desde la raíz del proyecto:

```bash
python -m unittest discover -s tests -v
```

Los experimentos requieren Python 3.10 o superior. Desde la raíz:

```bash
python backend/experimentos.py generar   # Genera las 15 instancias.
python backend/experimentos.py           # Ejecuta las 60 combinaciones.
python backend/analisis.py               # Genera el resumen de resultados.
```

Los resultados se guardan en `resultados/`.

---

<div align="center">

### Proyecto académico de Inteligencia Artificial

**8PuzzleIA**

Yosbiel Alejandro Díaz Cala

2026–2027

</div>
