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

8PuzzleIA es un proyecto académico orientado al estudio, implementación y evaluación experimental de algoritmos de búsqueda informada aplicados al problema clásico del 8-Puzzle.

La aplicación permite resolver configuraciones del tablero con los algoritmos **A\*** e **IDA\***, eligiendo entre dos heurísticas, visualizar las soluciones y analizar los resultados obtenidos. Se distribuye como ejecutable para Windows que puede usarse también desde el navegador del celular en la misma red Wi-Fi.

## Objetivos

- Implementar los algoritmos A\* e IDA\*.
- Evaluar diferentes heurísticas aplicadas al 8-Puzzle.
- Comparar el rendimiento de los algoritmos.
- Analizar el tiempo de ejecución, los nodos expandidos y la memoria utilizada.
- Visualizar las soluciones mediante una interfaz web.
- Realizar experimentos reproducibles.

## Algoritmos implementados

| Algoritmo | Descripción |
|---|---|
| A\* | Búsqueda informada que combina el coste acumulado y la estimación heurística. |
| IDA\* | Búsqueda mediante profundización iterativa basada en umbrales de la función de evaluación. |

### Heurísticas

- **Distancia Manhattan:** suma de las distancias horizontales y verticales de cada ficha respecto a su posición objetivo.
- **Fichas mal colocadas:** número de fichas que no se encuentran en su posición objetivo, excluyendo el espacio vacío.

Ambas heurísticas son admisibles, por lo que A\* e IDA\* siempre encuentran soluciones óptimas con cualquiera de las dos.

## Diseño experimental

El proyecto contempla un conjunto de 15 instancias distribuidas en cinco niveles de mezcla:

| Movimientos de mezcla | Instancias |
|---|---:|
| 5 | 3 |
| 10 | 3 |
| 15 | 3 |
| 20 | 3 |
| 25 | 3 |
| **Total** | **15** |

Cada instancia se evalúa mediante las cuatro combinaciones de algoritmos y heurísticas:

- A\* + Manhattan.
- A\* + fichas mal colocadas.
- IDA\* + Manhattan.
- IDA\* + fichas mal colocadas.

Esto representa un total de **60 ejecuciones experimentales**.

### Métricas de evaluación

- Tiempo de ejecución.
- Nodos expandidos.
- Memoria pico asignada por Python.
- Longitud de la solución.

> La longitud de mezcla representa los movimientos aleatorios aplicados desde el estado objetivo y no necesariamente la distancia óptima del estado generado.

## Aplicación web

La interfaz permite:

- Mezclar el tablero, mover fichas manualmente o cargar una configuración personalizada.
- Resolver el tablero con **A\*** o **IDA\***.
- Elegir la heurística **Manhattan** o **fichas mal colocadas** con el selector "Heurística".
- Reproducir la solución paso a paso.

La aplicación utiliza una arquitectura basada en:

| Tecnología | Función |
|---|---|
| Python | Implementación de algoritmos y lógica del backend. |
| Flask | Servidor web y comunicación con la aplicación. |
| HTML | Estructura de la interfaz. |
| CSS | Diseño visual. |
| JavaScript | Interactividad y comunicación con el backend. |

## Organización del proyecto

| Directorio | Contenido |
|---|---|
| `1_Informe/` | Informe académico en PDF y DOCX. |
| `2_Presentacion/` | Presentación académica. |
| `3_Propuesta/` | Documento de propuesta del proyecto. |
| `backend/` | Algoritmos, heurísticas, servidor Flask, experimentos y análisis. |
| `templates/` | Interfaz web de la aplicación. |
| `resultados/` | Instancias, resultados experimentales y resúmenes en CSV. |
| `tests/` | Pruebas automatizadas. |
| `documentacion_tecnica/` | Notas de organización del proyecto. |
| `.github/workflows/` | Compilación automática del ejecutable de Windows. |
| `iniciar.py` | Punto de entrada del ejecutable de Windows. |
| `requirements.txt` | Dependencias de ejecución. |
| `requirements-build.txt` | Dependencias adicionales para compilar el ejecutable. |

## Ejecutable de Windows

El ejecutable se genera automáticamente en GitHub Actions, por lo que no es necesario instalar Python ni Flask en el equipo.

### Descargar el ejecutable

1. Accede al repositorio en GitHub y abre **Actions**.
2. Selecciona el workflow **Compilar 8PuzzleIA para Windows**.
3. Abre la última ejecución completada en verde y descarga el artefacto `8PuzzleIA-Windows`.
4. Extrae el archivo ZIP y ejecuta `8PuzzleIA.exe`.

Si no existe una compilación reciente, puedes ejecutar el workflow manualmente con **Run workflow**.

> Los artefactos de GitHub Actions se conservan 7 días. Después de ese plazo, vuelve a ejecutar el workflow para generar uno nuevo.

### Usar la aplicación en la PC

Al ejecutar `8PuzzleIA.exe`, se abre el navegador automáticamente en:

`http://127.0.0.1:5000`

### Usar la aplicación desde el celular

1. Conecta la PC y el celular a la **misma red Wi-Fi**.
2. Ejecuta `8PuzzleIA.exe` en la PC.
3. En la ventana del programa aparecerá la dirección para el celular, por ejemplo `http://192.168.1.105:5000`.
4. Escribe esa dirección en el navegador Chrome del celular.

La primera vez que se ejecuta, Windows Defender Firewall puede preguntar si permites el acceso de **8PuzzleIA** a la red. Debes permitir el acceso en **redes privadas**. Si lo rechazas, el celular no podrá conectarse.

Si la conexión falla, revisa que ambos dispositivos estén en la misma red, que la red no tenga activado el aislamiento de clientes del router, y que no haya un VPN activo en la PC.

> La aplicación no tiene autenticación. Úsala solo en una red de confianza.

## Compilación automatizada

El ejecutable de Windows se compila únicamente en GitHub Actions. El workflow se ejecuta automáticamente al subir cambios a la rama `main`, y también puede iniciarse manualmente.

Cada ejecución:

1. Descarga el proyecto.
2. Instala las dependencias de compilación.
3. Ejecuta las pruebas automatizadas. Si alguna falla, no se genera el ejecutable.
4. Genera `8PuzzleIA.exe` con PyInstaller.
5. Publica el ejecutable y un archivo `LEEME.txt` como artefacto descargable.

## Pruebas automatizadas

Las pruebas verifican las heurísticas, los movimientos legales, la reconstrucción de la ruta, la resolubilidad de los tableros y la coincidencia de longitud óptima entre A\* e IDA\*.

Para ejecutarlas desde la raíz del proyecto:

```bash
python -m unittest discover -s tests -v
```

## Experimentos y análisis

Requiere Python 3.10 o superior. Desde la raíz del proyecto:

```bash
python backend/experimentos.py generar   # Genera las 15 instancias experimentales.
python backend/experimentos.py           # Ejecuta las 60 combinaciones.
python backend/analisis.py               # Genera el resumen de resultados.
```

Los resultados se guardan en la carpeta `resultados/`.

## Flujo de trabajo

El desarrollo se realiza en el repositorio, y los cambios se suben a GitHub desde Termux con `git push`. Al subir cambios a `main`, GitHub Actions genera el ejecutable de Windows.

---

<div align="center">

### Proyecto académico de Inteligencia Artificial

**8PuzzleIA**

Yosbiel Alejandro Díaz Cala

2026–2027

</div>
