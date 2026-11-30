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

El sistema permite resolver configuraciones del tablero mediante los algoritmos **A\*** e **IDA\***, utilizando distintas heurísticas, visualizar las soluciones y analizar los resultados obtenidos.

El proyecto integra una aplicación web interactiva, herramientas de experimentación, análisis estadístico, pruebas automatizadas y documentación académica.

## Objetivos

- Implementar los algoritmos A\* e IDA\*.
- Evaluar diferentes heurísticas aplicadas al 8-Puzzle.
- Comparar el rendimiento de los algoritmos.
- Analizar el tiempo de ejecución y los nodos expandidos.
- Visualizar las soluciones mediante una interfaz web.
- Realizar experimentos reproducibles.

## Algoritmos implementados

| Algoritmo | Descripción |
|---|---|
| A* | Búsqueda informada que combina el coste acumulado y la estimación heurística. |
| IDA* | Búsqueda mediante profundización iterativa basada en umbrales de la función de evaluación. |

### Heurísticas

- **Distancia Manhattan:** suma de las distancias Manhattan de cada ficha respecto a su posición objetivo.
- **Fichas mal colocadas:** número de fichas que no se encuentran en su posición objetivo, excluyendo el espacio vacío.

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

- A* + Manhattan.
- A* + fichas mal colocadas.
- IDA* + Manhattan.
- IDA* + fichas mal colocadas.

Esto representa un total de **60 ejecuciones experimentales**.

### Métricas de evaluación

- Tiempo de ejecución.
- Nodos expandidos.
- Longitud de la solución.

> La longitud de mezcla representa los movimientos aleatorios aplicados desde el estado objetivo y no necesariamente la distancia óptima del estado generado.

## Aplicación web

La aplicación utiliza una arquitectura basada en:

| Tecnología | Función |
|---|---|
| Python | Implementación de algoritmos y lógica del backend. |
| Flask | Servidor web y comunicación con la aplicación. |
| HTML | Estructura de la interfaz. |
| CSS | Diseño visual. |
| JavaScript | Interactividad y comunicación con el backend. |

La aplicación permite interactuar con el tablero y utilizar los algoritmos implementados para obtener y visualizar soluciones.

## Organización del proyecto

| Directorio | Contenido |
|---|---|
| `1_Informe/` | Informe académico en PDF y DOCX. |
| `2_Presentacion/` | Presentación académica. |
| `3_Propuesta/` | Documento de propuesta del proyecto. |
| `resultados/` | Instancias, resultados experimentales y resúmenes en CSV. |
| `backend/` | Backend, algoritmos, heurísticas, aplicación, experimentos y análisis. |
| `static/` | Recursos CSS y JavaScript. |
| `templates/` | Plantillas HTML. |
| `tests/` | Pruebas automatizadas. |
| `scripts/` | Scripts de verificación, ejecución, análisis, actualización de interfaz y utilidades. |
| `windows/` | Scripts auxiliares de instalación y arranque para Windows. |
| `documentacion_tecnica/` | Inventarios y notas técnicas de organización. |
| `iniciar.py` | Punto de entrada utilizado en el empaquetado de Windows. |
| `requirements-build.txt` | Dependencias adicionales para el proceso de compilación. |

## Ejecución en Android mediante Termux

Se requiere Python 3.10 o superior y Flask.

Instalación de dependencias:

```bash
pip install -r requirements.txt
```

### Comandos disponibles

| Comando | Función |
|---|---|
| `bash scripts/verificar.sh` | Verifica sintaxis y pruebas. |
| `python backend/experimentos.py generar` | Genera las instancias experimentales. |
| `bash scripts/ejecutar_experimentos.sh` | Ejecuta los experimentos. |
| `bash scripts/analizar.sh` | Realiza el análisis de resultados. |
| `bash scripts/iniciar.sh` | Inicia la aplicación web. |

La aplicación puede abrirse desde el propio teléfono mediante:

`http://127.0.0.1:5000`

### Acceso desde una PC mediante la red Wi-Fi

También es posible acceder a la aplicación desde una PC conectada a la misma red Wi-Fi que el teléfono donde se ejecuta Flask.

Para permitir conexiones desde otros dispositivos, Flask debe escuchar en todas las interfaces de red mediante `app.run(host="0.0.0.0", port=5000, debug=False)`.

Con el servidor iniciado mediante `bash scripts/iniciar.sh`, consulta la IP del teléfono en los detalles de la conexión Wi-Fi y accede desde el navegador de la PC utilizando esa dirección y el puerto 5000. Por ejemplo: `http://192.168.1.105:5000`, sustituyendo la IP por la correspondiente al teléfono.

Este acceso depende de que la red permita la comunicación entre ambos dispositivos. Si la conexión falla, un VPN, el firewall o el aislamiento de dispositivos del router pueden impedirla. Utiliza una red de confianza.

## Ejecución en Windows

El proyecto permite generar un ejecutable independiente de Windows mediante GitHub Actions y PyInstaller, sin necesidad de instalar Python ni Flask en el equipo donde se ejecuta.

### Ejecutar la aplicación

1. Accede al repositorio en GitHub y abre **Actions**.
2. Selecciona el workflow de compilación para Windows.
3. Ejecuta el workflow si no existe una compilación reciente.
4. Abre la ejecución completada y descarga el artefacto `8PuzzleIA-Windows`.
5. Extrae el archivo ZIP y ejecuta `8PuzzleIA.exe`.

El navegador se abrirá automáticamente y la aplicación estará disponible en:

`http://127.0.0.1:5000`

### Compilación automatizada

GitHub Actions prepara el entorno de Python, instala las dependencias, ejecuta PyInstaller y publica el ejecutable como artefacto descargable.

La compilación también puede iniciarse automáticamente al realizar cambios en las ramas configuradas en el workflow.

[Acceder a GitHub Actions](https://github.com/Yosbiel/8PuzzleIA/actions)

> Los artefactos de GitHub Actions tienen un periodo de almacenamiento limitado, determinado por la configuración de retención del workflow.

## Pruebas automatizadas

El proyecto incluye pruebas automatizadas para verificar el funcionamiento de los algoritmos y las heurísticas e identificar errores durante el desarrollo.

---

<div align="center">

### Proyecto académico de Inteligencia Artificial

**8PuzzleIA**

Yosbiel Alejandro Díaz Cala

2026–2027

</div>
