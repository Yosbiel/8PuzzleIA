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
| `resultados/` | Instancias, resultados experimentales y resúmenes en CSV. |
| `2_Presentacion/` | Presentación académica. |
| `3_Propuesta/` | Documento de propuesta del proyecto. |
| `backend/` | Backend, algoritmos, heurísticas, aplicación, experimentos y análisis. |
| `static/` | Recursos CSS y JavaScript. |
| `templates/` | Plantillas HTML. |
| `tests/` | Pruebas automatizadas. |
| `resultados/` | Instancias, resultados experimentales y resúmenes CSV. |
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
| `bash scripts/actualizar_interfaz_8puzzle.sh` | Actualiza la interfaz web mediante el script de automatización. |
| `bash scripts/descargar_paquetes.sh` | Descarga paquetes para el entorno Windows, según la configuración del script. |

La aplicación se abre localmente en:

`http://127.0.0.1:5000`

### Acceso desde una PC mediante la red Wi-Fi

También es posible ejecutar el servidor Flask en un teléfono Android mediante Termux y acceder a la aplicación desde una PC conectada a la misma red Wi-Fi.

Para habilitar este acceso, el servidor debe escuchar en todas las interfaces de red: `app.run(host="0.0.0.0", port=5000, debug=False)`.

#### Pasos

1. Conecta el teléfono y la PC a la misma red Wi-Fi.
2. Consulta la dirección IP del teléfono en los detalles de su conexión Wi-Fi.
3. En Termux, ejecuta el proyecto con `bash scripts/iniciar.sh`, desde la raíz del repositorio.
4. Mantén Termux abierto y el servidor en ejecución.
5. En el navegador de la PC, accede utilizando la IP del teléfono y el puerto 5000. Por ejemplo: `http://192.168.1.105:5000`. Sustituye la IP del ejemplo por la dirección real de tu teléfono.

En este modo, Android ejecuta Flask y la PC accede a la interfaz mediante la red local.

#### Consideraciones

- La IP puede cambiar, por lo que debes consultar la dirección actual del teléfono.
- Ambos dispositivos deben estar conectados a una red que permita la comunicación entre ellos.
- Un VPN puede interferir con la conexión.
- El aislamiento de dispositivos del router o el firewall puede impedir el acceso.
- Escuchar en `0.0.0.0` permite que otros dispositivos de la red intenten conectarse. Utiliza redes de confianza y mantén `debug=False`.

## Ejecución en Windows

El proyecto dispone de un proceso de compilación automatizado para generar un ejecutable independiente de Windows mediante GitHub Actions y PyInstaller.

> La versión compilada permite ejecutar la aplicación sin instalar Python ni Flask en el equipo donde se utiliza el ejecutable.

### Ejecutar la aplicación

1. Accede al repositorio en GitHub.
2. Abre la sección **Actions**.
3. Selecciona el workflow de compilación para Windows.
4. Ejecuta el workflow si no existe una compilación reciente.
5. Abre la ejecución completada y localiza el artefacto `8PuzzleIA-Windows`.
6. Descarga el artefacto generado.
7. Extrae el contenido del archivo ZIP.
8. Ejecuta `8PuzzleIA.exe`.

El navegador se abrirá automáticamente y la aplicación estará disponible en:

`http://127.0.0.1:5000`

### Compilación automatizada

El proceso de GitHub Actions realiza las siguientes tareas:

1. Obtiene el código del repositorio.
2. Prepara el entorno de Python en Windows.
3. Instala las dependencias de compilación.
4. Ejecuta PyInstaller.
5. Genera el ejecutable.
6. Publica el artefacto descargable.

La compilación también puede iniciarse automáticamente al realizar cambios en las ramas configuradas en el workflow.

[Acceder a GitHub Actions](https://github.com/Yosbiel/8PuzzleIA/actions)

> Los artefactos de GitHub Actions tienen un periodo de almacenamiento limitado y están disponibles durante el plazo de retención configurado en el workflow.

## Pruebas automatizadas

El proyecto incluye pruebas destinadas a verificar el comportamiento de los algoritmos y las heurísticas implementadas.

Estas pruebas permiten comprobar el funcionamiento de componentes fundamentales y detectar errores durante el desarrollo.

## Datos y documentación académica

El repositorio reúne los materiales relacionados con el desarrollo y evaluación del proyecto:

- Informe académico.
- Propuesta inicial.
- Presentación.
- Instancias experimentales.
- Resultados obtenidos.
- Scripts de automatización.
- Código fuente.
- Pruebas automatizadas.

---

<div align="center">

### Proyecto académico de Inteligencia Artificial

**8PuzzleIA**

Yosbiel Alejandro Díaz Cala

2026–2027

</div>
