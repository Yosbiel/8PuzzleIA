# 8-Puzzle IA

Proyecto académico para comparar A* e IDA* implementados en Python.

## Requisitos
- Python 3.10 o superior.
- Flask, instalado con `pip install -r requirements.txt`.

## Android con Termux
Desde esta carpeta:
- `bash verificar.sh` comprueba sintaxis y pruebas.
- `python backend/experimentos.py generar` crea 15 instancias.
- `bash ejecutar_experimentos.sh` ejecuta las 60 combinaciones.
- `bash analizar.sh` crea el resumen estadístico.
- `bash iniciar.sh` inicia el juego en `http://127.0.0.1:5000`.

## Windows
Descarga desde Termux los paquetes compatibles con Windows mediante
`bash descargar_paquetes.sh`. Copia la carpeta completa al PC y ejecuta
`instalar_windows.bat` y luego `iniciar_windows.bat`.
Se requiere Python 3.11 de 64 bits para esos paquetes.

## Diseño experimental
Se generan tres tableros para cada longitud de mezcla: 5, 10, 15, 20 y 25.
Cada tablero se resuelve con A* e IDA*, usando Manhattan y fichas mal colocadas.
Son 15 instancias y 60 ejecuciones. La longitud de mezcla es el número de
movimientos aleatorios desde el objetivo; no garantiza la profundidad óptima.
