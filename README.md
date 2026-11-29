# 8PuzzleIA

Aplicación web y proyecto académico para resolver y analizar el problema del 8-Puzzle mediante algoritmos de búsqueda informada, principalmente **A\*** e **IDA\***, utilizando las heurísticas de **Manhattan** y **fichas fuera de lugar**.

El proyecto permite ejecutar los algoritmos, visualizar el proceso de resolución y realizar experimentos para comparar su rendimiento mediante distintas métricas.

## Características

- Resolución del 8-Puzzle mediante A* e IDA*.
- Uso y comparación de las heurísticas Manhattan y fichas fuera de lugar.
- Interfaz web desarrollada con Flask.
- Visualización del proceso y de las soluciones.
- Ejecución y análisis de experimentos.
- Registro de resultados en archivos CSV.
- Pruebas automatizadas.
- Flujo de compilación para generar una aplicación ejecutable para Windows mediante GitHub Actions.

## Tecnologías

- Python
- Flask
- HTML
- CSS
- JavaScript
- Git y GitHub
- PyInstaller (para la compilación de Windows)

## Estructura del proyecto

```text
8PuzzleIA/
├── backend/                       # Aplicación y lógica de los algoritmos
│   ├── algoritmos.py
│   ├── heuristicas.py
│   ├── app.py
│   ├── experimentos.py
│   └── analisis.py
├── static/                         # CSS y JavaScript
├── templates/                      # Plantillas HTML
├── tests/                           # Pruebas automatizadas
├── scripts/                          # Scripts de utilidad
│   ├── archivo/                      # Scripts antiguos archivados
│   ├── actualizar_interfaz_8puzzle.sh
│   ├── analizar.sh
│   ├── descargar_paquetes.sh
│   ├── ejecutar_experimentos.sh
│   ├── iniciar.sh
│   └── verificar.sh
├── windows/                          # Scripts auxiliares para Windows
├── documentacion_tecnica/            # Inventarios y notas de organización
├── 1_Informe/                        # Informe académico
├── 2_Resultados/                     # Resultados y datos experimentales
├── 3_Scripts_y_Documentacion/        # Material documental histórico
├── 4_Codigo_Fuente/                  # Copia organizada del código
├── 5_Respaldo/                       # Archivos de respaldo
├── 6_Presentacion/                   # Presentación del proyecto
├── 7_Propuesta/                      # Propuesta académica
├── resultados/                        # Resultados usados por el proyecto
├── iniciar.py                         # Punto de entrada auxiliar
├── requirements.txt
└── requirements-build.txt
```

## Requisitos

- Python 3.10 o superior (se recomienda una versión compatible con Flask y las dependencias del proyecto).
- pip.
- Un navegador web.

## Instalación y ejecución

### 1. Instalar dependencias

Desde la raíz del repositorio:

```bash
pip install -r requirements.txt
```

### 2. Iniciar la aplicación

```bash
python backend/app.py
```

En Termux, también puedes iniciar la aplicación mediante el script:

```bash
bash scripts/iniciar.sh
```

Una vez iniciado Flask, abre en el navegador la dirección que aparezca en la terminal, normalmente:

```text
http://127.0.0.1:5000
```

Mantén la terminal abierta mientras utilizas la aplicación.

## Scripts de utilidad

Todos los scripts de uso habitual están en `scripts/` y se ejecutan desde la raíz del proyecto.

### Verificar código y pruebas

```bash
bash scripts/verificar.sh
```

### Ejecutar experimentos

```bash
bash scripts/ejecutar_experimentos.sh
```

### Analizar resultados

```bash
bash scripts/analizar.sh
```

### Actualizar la interfaz

```bash
bash scripts/actualizar_interfaz_8puzzle.sh
```

### Descargar paquetes para el entorno Windows

```bash
bash scripts/descargar_paquetes.sh
```

Consulta el contenido de cada script antes de ejecutarlo si necesitas conocer sus acciones o requisitos específicos.

## Experimentos

El proyecto incluye un conjunto de instancias del 8-Puzzle para evaluar los algoritmos y heurísticas.

El estudio experimental contempla 15 instancias, distribuidas en distintos niveles de mezcla, y compara las combinaciones de algoritmo y heurística. Se registran métricas de rendimiento y resultados de las ejecuciones para facilitar el análisis.

Los datos y resúmenes experimentales se almacenan en archivos CSV. El flujo de trabajo de experimentación y análisis se gestiona mediante los scripts y módulos incluidos en `backend/` y `scripts/`.

## Pruebas

Para ejecutar la verificación y las pruebas automatizadas:

```bash
bash scripts/verificar.sh
```

## Compilación para Windows

El repositorio incluye un flujo de GitHub Actions para compilar la aplicación en Windows utilizando PyInstaller.

1. Abre el repositorio en GitHub.
2. Accede a la pestaña **Actions**.
3. Selecciona el flujo de compilación de Windows.
4. Ejecuta el flujo manualmente si está disponible, o espera a que se active por los eventos configurados.
5. Cuando finalice correctamente, abre la ejecución correspondiente.
6. Descarga el artefacto `8PuzzleIA-Windows`.

El artefacto contiene la aplicación compilada para Windows. La compilación se realiza en GitHub Actions, por lo que no es necesario instalar PyInstaller en el teléfono para obtener el ejecutable.

## Datos y documentación académica

El proyecto mantiene sus materiales académicos en directorios separados:

- `1_Informe/`: informe del estudio.
- `2_Resultados/`: resultados y datos experimentales.
- `3_Scripts_y_Documentacion/`: material documental y scripts conservados.
- `4_Codigo_Fuente/`: copia organizada del código fuente.
- `5_Respaldo/`: respaldos.
- `6_Presentacion/`: presentación.
- `7_Propuesta/`: propuesta académica.

La documentación técnica adicional está en `documentacion_tecnica/`.

## Git

La rama de trabajo principal es `main`.

Para actualizar el repositorio remoto después de confirmar los cambios localmente:

```bash
git add -A
git commit -m "Descripción de los cambios"
git push origin main
```

## Autor

**Yosbiel Alejandro Díaz Cala**

Proyecto académico y de desarrollo sobre algoritmos de búsqueda aplicados al 8-Puzzle.
